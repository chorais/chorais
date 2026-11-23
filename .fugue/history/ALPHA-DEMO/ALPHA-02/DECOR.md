# Tranche DECOR — ALPHA-DEMO:2

> Authoritative promoted copy of `.fugue/state/ALPHA-DEMO/tranche-decor.md`
> (working-state staging mirror). Mutable while ALPHA-DEMO:2 is open;
> protected on ratification/closure.

Status: ACTIVE
DECOR anchor: DECOR-ALPHA-DEMO.2 (ALPHA-DEMO:2 Tranche Activation) — activated 2026-11-22 by Programme Authority (Authority Confirmation — ALPHA-DEMO:2 Opening)
Charter provenance: TIER-2 (authority-verbatim commissioning charter + named binding substitutes)
Structure: five sections per fugue-governance/decor-model.md §3

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| N-R2 | Demonstration First Prioritisation (ADOPTED, opening act) | Where competing implementation choices exist, prioritise: 1. End-User Demonstration Path; 2. Governed Congregation Execution; 3. Operator Visibility; 4. Developer Workflow Polish; 5. Ancillary Tooling. Justified by the ALPHA-DEMO:1 finding that Perspective C is the primary implementation gap while Perspectives A/B are predominantly Exists/Wiring. |

## Design

**Mandate:** perform the minimum implementation, integration and visibility work required to transform the verified AP-6 baseline into a complete three-perspective Alpha demonstration (commissioning act, Purpose). Scope discipline (opening act): ":2 is not authorised to broaden scope beyond the implementation paths already evidenced by ALPHA-DEMO:1."

**Work packages (commissioning act):**
- AD2-WP1 Wiring and Integration Batch — replay assertion wiring; `lattice persist` command; chord visualise path correction; X.9 session-log redirect; VITE_API_ENDPOINT consumption; Presence router mounting; Presence live endpoint integration; arbitration label correction; removal/replacement/exclusion of fabricated metrics from demonstration paths.
- AD2-WP2 Live Cognition Demonstration Path — one authoritative provider-backed route via the certified cluster pathway; DP-7-compliant, governed, repeatable, observable, evidence-producing. Provider expansion not authorised.
- AD2-WP3 End User Demonstration Surface — Prompt → Governed Congregation → Consensus → Governance Evidence → Trace Hash; prioritise simplicity, clarity, trust, explainability; not required to represent the final product experience.
- AD2-WP4 Lattice Demonstration Visualisation — visual representation of discovery, governance decisions, fail-closed outcomes, fabric relationships; demonstration objectives, not platform capability.

**Acceptance criteria:** AC-1 Developer (Author→Validate→Execute→Observe→Replay→Inspect Evidence, real artefacts); AC-2 Operator (execution/governance visibility, fail-closed controls, traceability; no fabricated metrics/decisions/evidence in the demonstrated path); AC-3 End User (Question→Governed Execution→Answer→Explanation→Evidence); AC-4 Governed Congregation (multiple personas, consensus ranking, governance outcomes, trace hash — certified provider route); AC-5 Lattice Visibility (discovery, fabric navigation, governance denial, fail-closed — real Lattice artefacts); AC-6 AP-1 compliance (all demonstration paths free of known fabricated capability; retained stubs documented, isolated, excluded from claims); AC-7 Alpha readiness.

**Exit expectations (opening act):** Developer Create→Validate→Execute→Replay→Inspect end-to-end; Operator Observe→Trace→Govern→Verify end-to-end; End User Ask→Receive→Understand→Trust end-to-end; the "Governed Congregation" scenario executable outside the test suite and visible to all three audience types. Success measured against D1–D4 (+D5 naming where useful).

**Design centre:** "one screen, one prompt, one congregation, one result, one explanation."

**Programme outcomes supported:** AD-SC-1…AD-SC-12 (charter §8) — this tranche is the first delivery tranche against all twelve; charter §10 closure condition input.

### Non-Goals

- Provider ecosystem expansion; governor-runtime activation; mesh federation; DF-B; DF-C; cross-node transparency work (commissioning act Out of Scope)
- Certification systems; stability programmes; RC-focused activities; GOV programme scope; DX programme scope outside demonstration necessity (same source)
- New concepts beyond ALPHA-DEMO:1-evidenced implementation paths (opening act)
- Final product experience for the end-user surface (commissioning act)
- ECOS-G/H/I objectives; standing-pause lifts (charter §7; §2)

## Extensions

Work authorised beyond the AP-6 as-is baseline — all **Authorised** (commissioning act) unless noted:

- W1–W8 wiring items (assessment SUCCESSOR_INPUTS §2.1 → AD2-WP1): replay assertion wiring; `lattice persist` subcommand; chord visualise path correction; X.9 session-log redirect; VITE_API_ENDPOINT consumption; Presence router mounting + live endpoint integration; fabricated-metrics removal/replacement/exclusion; arbitration label correction
- D2 live-cognition path: CLI cluster+provider rehearsal + OllamaClient `think`-parameter fix (Authorised; assessment Critical Path D2 → AD2-WP2)
- One-screen end-user surface: Svelte route over `sutarti POST /api/execute` + `GET /api/observe` with explanation panel fed by real governance outcomes, consensus ranking, trace hash (Authorised; Critical Path D3/D4 → AD2-WP3)
- Lattice DOT fabric visualisation (Authorised; assessment → AD2-WP4)
- D5 congregation naming over `ClusterModel` — optional, "where useful" (opening act); UX decision surfaced to Authority when reached

### Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| ALPHA-01 `closure-record.md` §9/§10; `SUCCESSOR_INPUTS.md` §2 | W1–W8 wiring items, D2 route, one-screen surface, Lattice visualisation | This tranche (AD2-WP1…WP4) | Adopted |
| ALPHA-01 `SUCCESSOR_INPUTS.md` §5 | ALPHA-DEMO:3 "Demonstration Readiness and Rehearsal" expectation | Recorded successor expectation (not this tranche) | Deferred |
| ALPHA-01 `SUCCESSOR_INPUTS.md` §5 | Synthesis voice, runbook production, scenario rehearsal | :3 territory | Deferred |
| ALPHA-01 `closure-record.md` §9 | ECOS dormancy marker promotion copy; roadmap §13 reconciliation | Programme-hygiene items outside :2 scope | Still Open |
| ALPHA-01 assessment §6 | Debt §A2 wiring split (Sutarti cluster demo scope, AP-1-honest framing) | :2 candidate pool — only if a commissioned WP requires it; cross-node transparency itself is out of scope | Adopted (bounded) |

### Inherited Programme Obligations

- AD-SC-1…12 delivery (charter §8, amended AD-AMD-01) — adopted by this tranche as first delivery pass (exit expectations define the demonstrated subset)
- AP-1…AP-6 principles (charter §4 + AD-A1) — adopted, binding on all work
- Debt-register §A3 (suite-green, owners unchanged) and §A4 (XM8 reconciliation, ECOS closure destination) — out of scope for this tranche
- Charter §6 controlled-expansion discipline (minimal, focused, demonstrably valuable, non-exhaustive) — adopted

## Constraints

- AP-6 demonstration baseline preservation (AD-A1; debt-register §B9) — work additive, traceable, demonstration-justified
- DP-7 provider boundary — remote Ollama `gemma4:12b` only (§B4); governs AD2-WP2 and AC-4
- XM8 freeze — digest `72586f2b…a328c6`; avoid pinned surfaces (§B5)
- O-R10 — no consensus→arbitration wiring (§B3); arbitration label correction must not create such wiring
- ADR-RX-01 standing pause (§B1); post-closure cluster activation gate (§B2); HITL-3 sentinels (§B6); protected areas (§B7); thirteen ECOS-F pauses incl. Lattice DF-B/DF-C uncommissioned (§B8)
- Commissioning-act out-of-scope list (see Non-Goals) — binding
- N-R2 prioritisation order binding on implementation sequencing
- Suite-green ownership outside ALPHA-DEMO (§A3) — demo build pinned at known-good baseline
- Provider claim discipline: outside-DP-7 providers carry zero validation evidence — not claimable (assessment)

## Opportunities

- D5 congregation naming (opening act: "where useful") — optional UX polish
- ALPHA-DEMO:3 rehearsal/runbook groundwork (scenario shortlist §5 of the assessment) — noted, not commissioned
- Debt §A2 Sutarti wiring items beyond what AD2-WP1 requires — candidate pool only
- ECOS dormancy marker promotion copy + roadmap §13 reconciliation — programme-hygiene opportunities if an authority act directs them

## Risks

- **AD-SC-12 scope creep** (assessment; Assessment Direction 01 warning): building a product instead of one credible journey. Mitigation: N-R2 ordering; design-centre quote; commissioning act "not required to represent the final product experience".
- **AP-1 leakage** — fabricated fixtures/metrics reaching the demonstrated path (assessment stubs register). Mitigation: AC-6 exclusion discipline; fabricated-metrics work item in AD2-WP1.
- **Provider-path fragility** — OllamaClient `think`-parameter gap / empty-response risk (`m5s3-ac1-ollama-demo.py:84-94`). Mitigation: D2 rehearsal before stage use; DP-7-only claims.
- **Wiring interactions** — D1→D3→D4 dependency chain; mounting Presence routers may expose previously dead code paths. Mitigation: sequence per N-R2; validate each leg against AC-2's no-fabrication rule.
- **XM8 pin breakage** — any demo change touching pinned files breaks loudly (C5). Mitigation: recommended items avoid pinned surfaces; loud break is intended signal if triggered.
- **Tranche-as-verdict risk** (authority framing: "most likely to determine whether ALPHA-DEMO succeeds or fails") — failure here has programme-level consequences. Mitigation: exit expectations are bounded and evidenced; debt §A dispositions prevent silent absorption of out-of-scope work.
