# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ALPHA-DEMO/ALPHA-02/session-log.md`

Status: ACTIVE
Tranche: ALPHA-DEMO:2
Megatranche/Branch: ALPHA-DEMO (programme domain)
Formal name: Implementation and Demonstration Integration
Opened: 2026-11-22
Authority grants:
  A1 pause lifts: none required — no standing pause names ALPHA-DEMO:2 or tranche-opening; the opening act reaffirms the tranche "shall remain governed by: AP-1 … all standing pauses" (carried, not lifted)
  A2 opening authorisation: Authority Confirmation — ALPHA-DEMO:2 Opening, "Status: APPROVED FOR OPENING … Authority Outcome: ALPHA-DEMO:2 OPENING APPROVED … Proceed with fugue-tranche-open for ALPHA-DEMO:2 – Implementation and Demonstration Integration" (2026-11-22; verbatim record `.fugue/history/ALPHA-DEMO/ALPHA-02/AUTHORITY-OPENING-ALPHA-02.md`)
  A3 precondition decisions: none required — all entry preconditions MET with cited evidence (no PENDING-DECISION / PAUSED / UNMET / UNKNOWN items queued)
DECOR anchor: DECOR-ALPHA-DEMO.2 (ALPHA-DEMO:2 Tranche Activation)
Charter provenance: TIER-2 (authority-verbatim charter issued directly with closure: ALPHA-DEMO:2 Commissioning Authority Act, `.fugue/history/ALPHA-DEMO/ALPHA-01/AUTHORITY-COMMISSIONING-ALPHA-02.md`; substitutes: ALPHA-DEMO programme-charter.md + AD-A1 + AD-AMD-01 + FM-M7 Closure Determination + ALPHA-01-GAP-ASSESSMENT.md — all named binding by the opening act)
Predecessor: ALPHA-DEMO:1 (record name ALPHA-01) — CLOSED 2026-11-22 · PASS (FM-M7); evidence: `.fugue/history/ALPHA-DEMO/ALPHA-01/AUTHORITY-CLOSURE-ALPHA-01.md`, `closure-record.md`, `TRANCHE_CLOSURE_REPORT.md`; inter-tranche reference: `.fugue/state/ALPHA-DEMO/prior-tranche.md`
Location (programme records): .fugue/history/ALPHA-DEMO/ALPHA-02/
Results location: tests/results/ALPHA-DEMO/ALPHA-02/

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| P1 | Programme governance artefacts present and consumed | MET | `.fugue/state/ALPHA-DEMO/` (tranche-map, prior-tranche, programme-inputs, programme-open-report) and `.fugue/history/ALPHA-DEMO/` (charter, completion model, map, debt register with §A dispositions) — consumed this opening |
| P2 | Predecessor closure evidenced | MET | ALPHA-DEMO:1 CLOSED · PASS (FM-M7, 2026-11-22): `AUTHORITY-CLOSURE-ALPHA-01.md` + `closure-record.md` + `TRANCHE_CLOSURE_REPORT.md` (`.fugue/history/ALPHA-DEMO/ALPHA-01/`) |
| P3 | AP-6 demonstration baseline intact | MET | chorais HEAD `bb596dbe` = origin/main (AP-6 chorais baseline); lattice `a48b2e4` (per ALPHA-D1 evidence); delta since baseline is additive governance records only (22 uncommitted paths, no baseline content modified — `git status`, 2026-11-22) |
| P4 | Governing inputs available (opening act list) | MET | ALPHA-01-GAP-ASSESSMENT.md (`tests/results/ALPHA-DEMO/ALPHA-01/`); programme-charter.md (+AD-A1, AD-AMD-01 recorded within); FM-M7 closure determination + commissioning act (verbatim, ALPHA-01 directory) |

## Standing Pauses Carried Forward

- ADR-RX-01 standing pause — no ADR-RX-01 implementation (`.fugue/history/ALPHA-DEMO/programme-debt-register.md` §B1)
- Post-closure cluster execution/activation + unfencing requires separate recorded authority (§B2)
- O-R10 consensus-before-arbitration binding (§B3)
- DP-7 provider-validation claim boundary — remote Ollama `gemma4:12b` (§B4); governs AD2-WP2
- XM8 freeze discipline — digest `72586f2b…a328c6` (§B5); recommended :2 items avoid pinned surfaces
- HITL-3 reference corpus sentinels (§B6)
- Protected areas — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required (§B7)
- Thirteen ECOS-F standing pauses carried unlifted; Lattice DF-B/DF-C uncommissioned (§B8)
- AP-6 demonstration baseline preservation (§B9)
- Commissioning-act out-of-scope list binding (provider expansion; governor-runtime activation; mesh federation; DF-B; DF-C; cross-node transparency; certification; stability; RC-focused; GOV scope; DX scope outside demonstration necessity)

## Authority Context (FM-M3 — informational)

Captured from the opening act (Phase 3A; informational, non-authoritative, non-scope-creating):

- **Design centre:** "one screen, one prompt, one congregation, one result, one explanation" — the strongest ALPHA-DEMO:1 finding; remains the tranche's design centre.
- **Scope discipline:** "ALPHA-DEMO:2 is not authorised to broaden scope beyond the implementation paths already evidenced by ALPHA-DEMO:1." Success measured against D1–D4 (+ D5 naming where useful), "rather than introducing new concepts."
- **Expected exit condition:** Developer (Create→Validate→Execute→Replay→Inspect), Operator (Observe→Trace→Govern→Verify), End User (Ask→Receive→Understand→Trust) each demonstrable end-to-end; most importantly the "Governed Congregation" scenario becomes executable outside the test suite and visible to all three audience types.
- **Authority framing:** "this is now the tranche most likely to determine whether ALPHA-DEMO succeeds or fails."
- No further authority context was requested or provided beyond the act; recorded as captured above.

## Transition Confidence

Score: 55 (MEDIUM)
Reason: TIER-2 provenance (−10) offset by explicit predecessor closure + ratification-grade FM-M7 evidence (+15), complete verbatim grants (+10), all preconditions MET (+15), consistent lineage (charter ↔ commissioning act ↔ closure record ↔ map ↔ registry refresh 41) (+10), state/repo agreement (+10; HEAD = AP-6 baseline, additive delta only). Disclosure: programme-open artefacts serve as the startup-state evidence base (no separate fugue-startup re-run for this domain — same disclosed substitution as :1); registry ALPHA-DEMO row (OPEN · INTER-TRANCHE, refresh 41) matched observed state at consult; this opening changes programme state to ACTIVE-TRANCHE and a registry refresh is proposed, not self-applied (FM-M5-APPLICATION-02).
