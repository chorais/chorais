# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ALPHA-DEMO/ALPHA-01/session-log.md` (record name ALPHA-01, per AUTHORITY-RENAME-ALPHA-01)

Status: ACTIVE
Tranche: ALPHA-DEMO:1
Megatranche/Branch: ALPHA-DEMO (programme domain)
Formal name: Opening Readiness Review and Demonstration Gap Assessment
Opened: 2026-11-22
Authority grants:
  A1 pause lifts: none required — no standing pause names ALPHA-DEMO:1 or tranche-opening (dispositioned in `.fugue/history/ALPHA-DEMO/ALPHA-01/session-log.md` §3); all pauses carried forward
  A2 opening authorisation: Directive ALPHA-D1 — "Following Completion / Immediately proceed with: fugue-tranche-open / Programme: ALPHA-DEMO / Tranche: ALPHA-DEMO:1 / Title: Opening Readiness Review and Demonstration Gap Assessment / including the FM-M3 Authority Context Review"; Recommendation: "Yes, proceed with ALPHA-DEMO:1. But commit and push Lattice 7:1 first."; confirmed by "Authority Confirmation — ALPHA-DEMO:1 Activation Confirmation … Authority Outcome: ALPHA-DEMO:1 STATUS: APPROVED FOR ACTIVATION" (2026-11-22; verbatim records at `.fugue/history/ALPHA-DEMO/DIRECTIVE-ALPHA-D1.md` and `.fugue/history/ALPHA-DEMO/ALPHA-01/session-log.md` §5)
  A3 precondition decisions: none required — all entry preconditions MET with cited evidence (no PENDING-DECISION / PAUSED / UNMET / UNKNOWN items queued)
DECOR anchor: DECOR-ALPHA-DEMO.1 (ALPHA-DEMO:1 Tranche Activation)
Charter provenance: TIER-2 (documentary substitutes: programme-charter.md Successor Recommendation + §5 scope + §8 AD-SC-1…12; programme-map.md topology; programme-completion-model.md; Directive ALPHA-D1; Activation Confirmation with N-R1)
Predecessor: none (first tranche of ALPHA-DEMO) — programme lineage: ECOS-F:7 CLOSED / ECOS-F CLOSED / ECOS DORMANT; evidence: CT-1-RECONCILIATION-DETERMINATION recorded in `.fugue/history/ALPHA-DEMO/programme-charter.md`; registry refresh 41
Location (programme records): .fugue/history/ALPHA-DEMO/ALPHA-01/
Results location: tests/results/ALPHA-DEMO/ALPHA-01/

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| P1 | Programme governance artefacts present and consumed | MET | charter, completion model, map, debt register (`git ls-files` — tracked at `bb596dbe`); inputs report + open report + tranche map (`.fugue/state/ALPHA-DEMO/`) |
| P2 | AP-6 demonstration baseline committed and recoverable | MET | chorais `main` `bb596dbe` pushed to `origin/main` (AD-AMD-01 edits verified tracked); lattice `main` `a48b2e4` pushed (`bd32d97..a48b2e4`), working tree clean — ALPHA-D1 execution evidence (`.fugue/history/ALPHA-DEMO/DIRECTIVE-ALPHA-D1.md` §Execution Evidence) |
| P3 | ALPHA-D1 disposition (Lattice 7:1 commit/push) complete | MET | same evidence as P2; no additional implementation performed (hygiene only) |

## Standing Pauses Carried Forward

- ADR-RX-01 standing pause — no ADR-RX-01 implementation (`.fugue/history/ALPHA-DEMO/programme-debt-register.md` §B1)
- Post-closure cluster execution/activation + unfencing requires separate recorded authority (§B2)
- O-R10 consensus-before-arbitration binding (§B3)
- DP-7 provider-validation claim boundary — remote Ollama `gemma4:12b` (§B4)
- XM8 freeze discipline — digest `72586f2b…a328c6` (§B5)
- HITL-3 reference corpus sentinels (§B6)
- Protected areas — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required (§B7)
- Thirteen ECOS-F standing pauses carried unlifted; Lattice DF-B/DF-C uncommissioned (ADR-0142 AD-05) (§B8)
- AP-6 demonstration baseline preservation (§B9)

## Authority Context (FM-M3 — informational)

- Authority direction at activation: the FM-M3 review must explicitly answer the strategic question — "If an informed observer watched a 15-minute live demonstration of Chorais today, what would they remember 24 hours later?" — evaluated separately for Developer, Operator and End-User perspectives; the answer drives ALPHA-DEMO:2+ prioritisation. Objective: identify and amplify memorability, differentiation, adoption potential — not merely demonstrate functionality.
- Additional assessment requirement: :1 must produce a **Perspective C Critical Path** (minimum user-facing experience, required implementation effort, dependencies, blockers, estimated tranche placement) — the Authority expects AD-SC-12/Perspective C to be the most probable source of new implementation work and wants that conclusion formally evidenced.
- Governance position: informational, non-authoritative, non-scope-creating (FM-M3) — captured as assessment framing; binding scope remains DECOR + session log.

## Transition Confidence

Score: 55 (MEDIUM)
Reason: TIER-2 provenance (−10, structurally expected for a programme's first tranche) offset by explicit programme-lineage closure evidence (+15), complete verbatim grants (+10), all preconditions MET (+15), consistent lineage charter↔map↔registry (+10), state/repo agreement (+10). No contradictions detected. Substitution disclosed: today's programme-open artefacts serve as the startup-state evidence base; no separate fugue-startup re-run exists for this domain.
