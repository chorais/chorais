# FM-D3 — Existing Fugue Lifecycle and Gap Assessment

Commission §§1, 4 · Executor: Zed · Date: 2026-12-15. Governing question (§4): how should Fugue recognise, classify and disposition project working artefacts, then associate their continuing work and evidence with the correct programme, tranche and workstream lifecycle?

## 1. Governing Sources Inspected

| Source | Location | Coverage |
|---|---|---|
| Fugue Governance Core | `.agents/skills/fugue-governance/SKILL.md` | §7 History Root; §8 Record-Class Model (five classes, Promotion semantics, Project Artefact rules); §9 tranche/programme lifecycle (dormancy FM-M5, registry FM-M5-APPLICATION-02) |
| Fugue Work Model | `.agents/skills/fugue-governance/work-model.md` | L77–80 binding session-log rule; L328/L372 session log as tranche record |
| Execution model | `.agents/skills/fugue-governance/execution-model.md` | Evidence-discipline role of session logs (L354, L364) |
| Tranche lifecycle | `.agents/skills/fugue-tranche-open/SKILL.md` | Record locations; opening session log; placement/anti-bleed rule L574–586 |
| Tranche closure | `.agents/skills/fugue-tranche-closure/SKILL.md` | Closure evidence consumption; record protection at closure |
| Reconciliation | `.agents/skills/fugue-reconcile/SKILL.md` | Consumption of tranche recorded outputs |
| Fugue config | `.fugue/fugue-config.yaml` | `tranche_based_execution`, `session_logging`, `test_results_path`, `design_directory` (approval-required), history exception |
| PWA surface | `.fugue/work/README.md` (PWA-1..PWA-8, AS-T2-D1) | Project Working Artefact stratum; PWA-6/CR-05 external-authority disposition |
| Future concerns | `.fugue/future/` (register, FCQR process) | Deferred-work routing |
| ADR lifecycle | `docs/adr/` corpus; `.fugue/work/adr-candidates/` (CM-1..CM-5) | Specialised ADR governance |
| XM8 preservation | XM8 ledgers + programme history | Specialised freeze/re-freeze governance |
| Prior methodology art | `.fugue/history/governance/FM-M4/` (gap analyses), FM-M6-CANDIDATE | Pre-identified gaps (project working artefacts stratum, cross-cutting ownership, themes) |

## 2. What Existing Governance Already Covers (no change needed)

1. **Record classes and locations** — Working State (`.fugue/state/`), Programme Records (history root), Ratified Records, Archived Records, Project Artefacts, plus the permissive PWA stratum (`.fugue/work/`) are all defined with authority and mutability semantics (Governance Core §8; PWA-1..8).
2. **Commissioning and implementation authority** — workstream commissioning via Authority instruments in programme history; implementation only under an open active tranche; R-17-4 serial commissioning.
3. **Session logging at tranche open** — the tranche-open skill creates `session-log.md` at `<history root>/<programme>/<tranche>/` and binds narrative scope and anti-bleed.
4. **Recorded-output mutability and closure protection** — config history exception + Ratified Records at closure.
5. **Future-concern routing** — `.fugue/future/` register and FCQR.
6. **Specialised lifecycles** — ADR (corpus + candidates), FCQR, XM8 all pre-established and out of scope for any generalisation.
7. **Programme/tranche state and discovery** — state domains authoritative; registry derived (R-1..R-6).

## 3. Methodology Gaps (F-codes continue WR-D1 F1/F2)

- **G-A — Work-state disposition lifecycle (WR-D1 F1, confirmed).** No established lifecycle defines archival, relocation, retirement or historical promotion of project working artefacts. Every transition currently requires a bespoke PWA-6/CR-05 authority act (D-ACT-1..4 each needed one). Repetition cost and inconsistency risk grow with every commission.
- **G-B — Mid-tranche session-log establishment.** The tranche-open skill creates session logs only at opening. Adoption for an already-open tranche (C-1) was resolved act-specifically (WS-5 recording determination); no general rule defines the establishment procedure (disclosure, anchor, no-backfill) or when it is required.
- **G-C — Substantial in-flight artefacts without a work/ surface.** Where an Authority discourages `.fugue/work/` (post D-ACT-1-ACCEPTANCE disposition §5) and an artefact exceeds session-log narrative (C-2), no rule names the compliant home (repo convention locations vs a narrow Authority-named working surface).
- **G-D — Artefact-to-programme/tranche association (FM-M6-CANDIDATE gap).** How a project working artefact attaches to an open tranche, a closed tranche, a tranche-less programme, another programme, or no owner is unformalised; "open tranche ≠ owner of everything" is practised but not written as a rule.
- **G-E — Reference migration.** Additive old-to-new reference mapping (DACT1-D4) is precedent; no rule requires mappings, forbids citation-breaking moves, or governs redirects/indices.
- **G-F — Cross-programme transfer.** Owner-gated transfer (D-ACT-2, D2-G1..G10) is act-specific; no general rule states the approval requirement or the "no transfer reopens a closed programme" boundary.
- **G-H — Historical promotion outside tranche closure.** Governance Core §8 defines Promotion (Working State → Programme Records) but not bulk evidence preservation into an open tranche's record node with retirement of working copies — the D-ACT-1 pattern.
- **G-I — Retirement eligibility.** Dependency-free retirement (D-ACT-3) has no general criteria (dependency sweep, digest recomputation, citation preservation, stop-on-dependency).

## 4. Coverage Verdict

Existing governance covers the **static** model (classes, locations, authority semantics) and the **forward** lifecycle (commission → implement → record → reconcile → close) but leaves the **work-state transition** layer (G-A..G-I) to bespoke authority acts. This is exactly the gap WR-D1 F1/F2 identified and D-ACT-4 deferred to methodology formalisation. FM-WA-05 PASS: the boundary between binding rules (§2) and proposed changes (FM-D5..FM-D10) is explicit throughout this package.
