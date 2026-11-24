# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ALPHA-DEMO/ALPHA-03/session-log.md`

Status: ACTIVE
Tranche: ALPHA-DEMO:3
Megatranche/Branch: ALPHA-DEMO (programme domain)
Formal name: Demonstration Readiness and Rehearsal
Opened: 2026-11-23
Authority grants:
  A1 pause lifts: none required — no standing pause names ALPHA-DEMO:3 or tranche-opening; the commissioning act binds "Only demonstration-oriented implementation may be undertaken" (carried, not lifted)
  A2 opening authorisation: Authority Opening Confirmation — ALPHA-DEMO:3, "Status: APPROVED FOR OPENING … Opening Determination: ALPHA-DEMO:3 STATUS: OPEN … Begin with AD3-WP1 before visual integration" (2026-11-23; verbatim record `.fugue/history/ALPHA-DEMO/ALPHA-03/AUTHORITY-OPENING-ALPHA-03.md`)
  A3 precondition decisions: none required — all entry preconditions MET with cited evidence (session log §3)
DECOR anchor: DECOR-ALPHA-DEMO.3 (Demonstration Readiness and Rehearsal) — APPROVED (opening act)
Charter provenance: TIER-2 (authority-verbatim commissioning act `.fugue/history/ALPHA-DEMO/ALPHA-02/AUTHORITY-COMMISSIONING-ALPHA-03.md` + opening confirmation act; binding substitutes per :1/:2 pattern: ALPHA-DEMO programme-charter.md + AD-A1 + AD-AMD-01 + ALPHA-01-GAP-ASSESSMENT.md + ALPHA-02 closure and posture assessment)
Predecessor: ALPHA-DEMO:2 (record name ALPHA-02) — CLOSED 2026-11-23 · PASS (FM-M7 Acceptance and Closure Act); evidence: `.fugue/history/ALPHA-DEMO/ALPHA-02/AUTHORITY-CLOSURE-ALPHA-02.md`, `TRANCHE_CLOSE_SUMMARY.md`, `state/` archive; inter-tranche reference: `.fugue/state/ALPHA-DEMO/prior-tranche.md`
Baseline discipline: ALPHA-D3 (2026-11-23) — the :2 implementation state is preserved as the pre-ALPHA-DEMO:3 demonstration baseline; :3 work is evaluated as additive (verbatim: `.fugue/history/ALPHA-DEMO/AUTHORITY-ALPHA-D3.md`; commit completion held by the Authority per the ALPHA-D1 pattern)
Location (programme records): .fugue/history/ALPHA-DEMO/ALPHA-03/
Results location: tests/results/ALPHA-DEMO/ALPHA-03/

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| P1 | Programme governance artefacts present and consumed | MET | `.fugue/state/ALPHA-DEMO/` reconciled 2026-11-23 (prior-tranche :2 frame; tranche-map :3 row; tranche-decor staged DECOR-ALPHA-DEMO.3) and `.fugue/history/ALPHA-DEMO/` (charter, completion model, map with recorded progression, debt register, ALPHA-D3) |
| P2 | Predecessor closure evidenced | MET | ALPHA-DEMO:2 CLOSED · PASS (FM-M7, 2026-11-23): `AUTHORITY-CLOSURE-ALPHA-02.md` + `TRANCHE_CLOSE_SUMMARY.md` + `state/` archive (`.fugue/history/ALPHA-DEMO/ALPHA-02/`) |
| P3 | Implementation baseline preserved (ALPHA-D3) | MET (evidence recorded; commit completion with Authority) | chorais HEAD `bb596dbe` = origin/main with 167 uncommitted :2-delta paths; lattice HEAD `a48b2e4` = origin/main with 5 uncommitted fabric-delta paths (`git status`, 2026-11-23). ALPHA-D3 directs preservation mirroring the ALPHA-D1 pattern (Authority commit); baseline-preservation evidence recorded in ALPHA-03 session log §6 |
| P4 | Governing inputs available | MET | Commissioning act + opening confirmation act (verbatim); `AD2-AC-POSTURE-ASSESSMENT.md`; `ALPHA-01-GAP-ASSESSMENT.md` (recall test §3, stubs register §4, scenario shortlist §5) |

## Standing Pauses Carried Forward

- ADR-RX-01 standing pause — no ADR-RX-01 implementation (§B1)
- Post-closure cluster execution/activation + unfencing requires separate recorded authority (§B2)
- O-R10 consensus-before-arbitration binding (§B3)
- DP-7 provider-validation claim boundary — remote Ollama `gemma4:12b` (§B4); governs every live stage moment
- XM8 freeze discipline — digest `72586f2b…a328c6` (§B5)
- HITL-3 reference corpus sentinels (§B6)
- Protected areas — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required (§B7)
- Thirteen ECOS-F standing pauses carried unlifted; Lattice DF-B/DF-C uncommissioned (§B8)
- AP-6 demonstration baseline preservation (§B9) — additive change only against the ALPHA-D3-preserved :2 baseline
- Commissioning-act out-of-scope list binding (provider expansion; ECOS reactivation; mesh membership/placement; federation; certification programmes; stability programmes; governance-runtime expansion; major platform development)

## Authority Context (FM-M3 — informational)

Captured from the opening act (informational, non-authoritative, non-scope-creating):

- **Primary objective:** "prove not merely that Chorais works, but that observers can understand why it matters."
- **Programme transition:** Capability Construction → Capability Communication.
- **Execution order:** AD3-WP1 (Narrative and Story Architecture) first, before visual integration and demonstration polish.
- **FM-M3 Strategic Context Requirement:** during AD3-WP1, evidence-based determination of the three moments that must be shown to a technically sophisticated observer in a single demonstration (candidates named: Governed Congregation; Compiler Refuses To Guess; Lattice Fail-Closed Fabric Visualisation).
- **Lattice direction:** first-class demonstration asset; AD3-WP3 amended to evaluate Standalone vs Presence-Integrated Fabric Experience with a recommendation owed on demonstration impact.

## Transition Confidence

Score: 70 (MEDIUM-HIGH)
Reason: TIER-2 provenance with dual verbatim acts (commissioning + opening confirmation) (+15), explicit predecessor closure + ratification-grade FM-M7 evidence (+15), complete verbatim grants including three named rulings (+10), all preconditions MET (+15), consistent lineage including ALPHA-D3 baseline discipline mirroring D1 (+10), prior-pattern familiarity (:1/:2 executed by same executor) (+5). Disclosure: commit completion for ALPHA-D3 rests with the Authority (D1 pattern); state/repo agreement verified at consult (`git status` both repos, 2026-11-23).
