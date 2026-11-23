# Tranche DECOR — ALPHA-DEMO:1

Status: ACTIVE
DECOR anchor: DECOR-ALPHA-DEMO.1 (ALPHA-DEMO:1 Tranche Activation) — activated 2026-11-22 by Programme Authority (Activation Confirmation)
Charter provenance: TIER-2
Structure: five sections per fugue-governance/decor-model.md §3
Staging mirror: `.fugue/state/ALPHA-DEMO/tranche-decor.md`
Record name: ALPHA-01 (renamed from Tranche-1 per `.fugue/history/ALPHA-DEMO/AUTHORITY-RENAME-ALPHA-01.md`, 2026-11-22)

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| N-R1 | ALPHA-DEMO:1 Classification Matrix (adopted and binding, Activation Confirmation 2026-11-22) | The gap-assessment matrix classifies every capability as **Exists** (demonstrably present within the committed AP-6 baseline) / **Wiring Gap** (capability exists but requires integration or connection work) / **Controlled Implementation** (new work permitted under Charter §6) / **Deferred** (responsibility remains with ECOS, GOV, DX, RC or successor programme); applied independently across Perspective A (Developer), B (Operator), C (End User) and across AD-SC-1…12; the resulting matrix is an authority input into all future ALPHA-DEMO tranche planning |

## Design

- **Mandate:** Opening Readiness Review and Demonstration Gap Assessment — establish, with evidence, the shortest achievable route from the committed ECOS baseline to a compelling developer, operator and end-user demonstration (ALPHA-D1 + Activation Confirmation).
- **Supported programme outcomes** (`.fugue/history/ALPHA-DEMO/programme-completion-model.md`): Outcomes 1–7 and acceptance criteria AD-SC-1…12 — :1 evidences their current satisfaction state rather than satisfying them.
- **Exit expectations** (what closure/ratification will require):
  1. Gap-assessment matrix: AD-SC-1…12 × four classifications (N-R1), independently per Perspective A/B/C, every cell evidence-cited against the committed AP-6 baseline.
  2. **Perspective C Critical Path**: minimum user-facing experience, required implementation effort, dependencies, blockers, estimated tranche placement — formally evidencing (or refuting) the expectation that AD-SC-12 is the dominant source of new §6 implementation work.
  3. Memorability analysis: the FM-M3 strategic question answered separately per perspective, driving ALPHA-DEMO:2+ prioritisation.
  4. Disposition of debt-register §A rows (A1 already dispositioned by ALPHA-D1; A2, A3, A4 dispositioned here).
  5. Demonstration scenario shortlist under AP-1 verification (acceleration review Deliverables 3 & 9 as raw material).
  6. Readiness verdict for commissioning ALPHA-DEMO:2.

### Non-Goals

- No implementation, integration, or visualisation work — :1 is a read-only review tranche (expected posture confirmed at activation).
- No modification of `docs/adr/`, `docs/design/`, `docs/architecture/` (unless a subsequent authority act explicitly permits).
- No lift of any standing pause; no ECOS-G/H/I, GOV, DX or RC work.
- No completion of AD-SC-1…12 themselves — :1 assesses, it does not deliver the demonstration.

## Extensions

- **WS-1 Gap-assessment matrix** (Authorised — ALPHA-D1 Additional Direction + N-R1): capability classification across AD-SC-1…12 × perspectives A/B/C against the committed baseline.
- **WS-2 Perspective C Critical Path** (Authorised — Activation Confirmation "Additional Assessment Requirement"): minimum end-user experience, effort, dependencies, blockers, tranche placement.
- **WS-3 Memorability analysis** (Authorised — Activation Confirmation FM-M3 guidance): 24-hour-recall question per perspective.
- **WS-4 Debt §A disposition** (Inherited — `.fugue/history/ALPHA-DEMO/programme-debt-register.md` Disposition Rule): A1 (dispositioned by ALPHA-D1 — commit executed), A2, A3, A4 dispositioned with recorded destinations.
- **WS-5 Demonstration scenario shortlist** (Inherited — programme-map ALPHA-DEMO:1 mandate row).

**DECOR mutation (2026-11-22, Assessment Direction 01 — verbatim record: `ASSESSMENT-DIRECTION-01.md`):**
- **WS-1A Demonstration Value Score** (Authorised — Assessment Direction 01): every matrix capability scored 1–5 (5 = critical to audience understanding … 1 = invisible to most observers), assessed independently of implementation effort; prevents :2 becoming effort-driven instead of value-driven. Controlled Implementation + Value 5 = early candidate; Exists + Value 1 = possible stage-time cut.
- **WS-3 form fixed — 24-Hour Recall Test**: "What was special about Chorais?" answered independently per perspective (Developer hypotheses: Chord, deterministic replay, governance evidence; Operator: Presence, observability, governance controls; End User: multi-persona assistance, trustable answers, collaborative reasoning), distinguishing sticky concepts from merely technically interesting.
- **AD-SC-12 scoping warning** (assessment framing): credible single-journey user demonstration, not product construction; search target "the smallest user experience that makes Chorais immediately understandable" (one screen / one prompt / one congregation / one result / one explanation).
- **Evidence domains authorised** (parallel passes, central synthesis): Chord; Chorais Runtime; Presence; Sutarti; Ensemble/DX Surfaces; Cognition/Chorus Execution; Lattice.

### Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| None — first tranche of ALPHA-DEMO; no predecessor tranche exists | — | — | — |

Debt-register §A rows are consumed as assessment inputs (WS-4), not routed DECOR items.

### Inherited Programme Obligations

- None routed to ALPHA-DEMO by name (`.fugue/state/ALPHA-DEMO/programme-inputs.md` §1). §A items are adjacent-visible, not obligations.

## Constraints

- ADR-RX-01 standing pause — no ADR-RX-01 implementation (`programme-debt-register.md` §B1).
- Post-closure cluster execution/activation + unfencing requires separate recorded authority (§B2).
- O-R10 consensus-before-arbitration binding (§B3).
- DP-7 provider-validation claim boundary — remote Ollama `gemma4:12b`; governs AD-SC-3 evidence interpretation (§B4).
- XM8 freeze discipline — digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6` (§B5).
- HITL-3 reference corpus sentinels — 5 parse/IR regression sentinels (§B6).
- Protected areas — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required; `archive/` always (§B7; `.fugue/fugue-config.yaml` `protected:`).
- Thirteen ECOS-F standing pauses carried unlifted; Lattice DF-B/DF-C uncommissioned (ADR-0142 AD-05) (§B8).
- AP-6 — all assessment references the committed baseline (`bb596dbe` chorais; `a48b2e4` lattice); no reopen of completed ECOS work (§B9; AD-A1).
- AP-1 truthfulness — every matrix cell must distinguish implemented capability from wired/unwired/stubbed code (charter §4).
- Read-only posture for this tranche (Activation Confirmation, Protected Areas).
- Programme principles AP-1…AP-6 apply in full (charter §4, AD-A1).

## Opportunities

- Candidate scenario reuse from the certified demonstration surfaces verified live 2026-11-22 (`.fugue/state/ALPHA-DEMO/programme-inputs.md` §5) — accelerates :2 scenario construction without new work.
- Direct commissioning of ALPHA-DEMO:2 immediately upon :1 closure, using the matrix + Perspective C Critical Path as the commissioning evidence base.
- Memorability-driven prioritisation may retire low-recall planned demos early, reducing :2 scope.

## Risks

- **AD-SC-12 / Perspective C substrate absence** — no user-facing surface exists in the baseline (operator-facing only); likely dominant §6 implementation item (acceleration review evidence; to be formally evidenced by WS-2).
- **DP-7 boundary** may constrain how AD-SC-3 (live provider cognition) can be truthfully demonstrated without a recorded claim-boundary decision (§B4).
- **Suite-green drift** (debt §A3) complicates demo baseline pin selection at known-good commit.
- **XM8 pinned-file changes break loudly** — demo plumbing touching pinned surfaces triggers an authority-owned re-freeze event (§B5).
- **Sutarti HTTP-boundary stubs** (`join_mesh`, `/api/registry/merge`) may force truthful scoping of cross-node topology demonstrations (debt §A2).
- **"Register Revision 11" basis never located in the record** — treated as authoritative assertion; verify if a ruling depends on it (carried flag).
