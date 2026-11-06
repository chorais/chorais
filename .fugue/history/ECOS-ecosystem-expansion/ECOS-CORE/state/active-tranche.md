# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-CORE/session-log.md`

Status: ACTIVE
Tranche: ECOS-CORE
Megatranche/Branch: ECOS (ECOS-ecosystem-expansion)
Formal name: Plugin Foundation Implementation (ECOS Programme Extension)
Opened: 2026-11-04
Authority grants:
  A1 pause lifts: none required — no standing pause names this tranche or tranche-opening (all inherited pauses restated as carried forward; see Standing Pauses Carried Forward)
  A2 opening authorisation: "Proceed with ECOS-CORE Plugin Foundation Implementation." (user commission, ECOS-CORE — Plugin Foundation Implementation Programme, Status: PROPOSED → authorised by this directive, 2026-11-04)
  A3 precondition decisions: one — topology amendment, verbatim: "Replace: ECOS-D ↓ ECOS-E with: ECOS-D ↓ ECOS-CORE ↓ ECOS-E" (user commission, Position In The Roadmap; tranche-map Opening rules authorise topology amendment through recorded authority)
DECOR anchor: DECOR-ECOS.5 (ECOS-CORE Tranche Activation)
Charter provenance: TIER-3 (user-supplied mandate — the ECOS-CORE commission; the promoted opening record serves as the charter-of-record. The ECOS-D successor charter `ECOS-D/SUCCESSOR_TRANCHE_CHARTER.md` is DRAFT/NOT APPROVED and names ECOS-E — it was NOT consumed for this opening. Lifecycle gap noted: ECOS-D closed without leaving a charter for this tranche.)
Predecessor: ECOS-D — CLOSED 2026-10-22 (plain, no reservations); evidence: `.fugue/state/ecos/prior-tranche.md` §Closure Authority + §Final Disposition; AD-ECOS-D-R1 (ratification) + AD-ECOS-D-CLOSE-REVIEW-01 (closure); records `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`
Location (programme records): `.fugue/history/ECOS-ecosystem-expansion/ECOS-CORE/`
Results location: `tests/results/ECOS/ECOS-CORE/`

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| P1 | Inter-tranche state confirmed; no active tranche | MET | `.fugue/state/ecos/` contains only tranche-map.md, prior-tranche.md, programme-inputs.md, programme-open-report.md, ecos-readiness/ — no active-tranche.md, no dormancy marker (verified 2026-11-04) |
| P2 | Predecessor ECOS-D closure evidence | MET | `.fugue/state/ecos/prior-tranche.md` §Closure Authority / §Final Disposition; `.fugue/state/ecos/tranche-map.md` Closure update (2026-10-22); AD-ECOS-D-R1 + AD-ECOS-D-CLOSE-REVIEW-01 |
| P3 | Architectural basis ratified — ADR-0101…ADR-0106 | MET | Ratification acts AD-ADR-010X-RATIFICATION-01, filed 2026-10-27/28; evidence under `.fugue/history/ECOS-ecosystem-expansion/ADR-010X-RATIFICATION/`; highest `docs/adr/` = ADR-0106 (registry refresh 9 verification) |
| P4 | Successor charter consumption | MET (TIER-3) | No charter exists for this tranche; ECOS-D's draft charter names ECOS-E only. Mandate consumed from the user commission verbatim (A2); opening record = charter-of-record. A2 verbatim recorded above |
| P5 | Topology position — ECOS-CORE inserted between ECOS-D and ECOS-E | Resolved by A3 | Verbatim topology amendment: "Replace: ECOS-D ↓ ECOS-E with: ECOS-D ↓ ECOS-CORE ↓ ECOS-E" (commission Position In The Roadmap; tranche-map Opening rules: "Topology is a recorded starting topology, not frozen — amendable through recorded authority") |
| P6 | Standing pauses naming this tranche | MET (none) | Standing-pause review found no pause naming ECOS-CORE or tranche-opening; A1 grant "none required"; all pauses carried forward unlifted |
| P7 | Startup-state currency | MET (documented substitution) | `.fugue/state/startup-report.md` is session-scoped and was retired at ECOS-D closure. Startup state reconstructed from `.fugue/state/ecos/tranche-map.md`, `prior-tranche.md`, and `.fugue/programmes/INDEX.md` (refresh 10, 2026-11-04) — all current as of 2026-11-04. Recorded substitution precedent; no contradiction found |

## Standing Pauses Carried Forward

- ADR-RX-01 "No ADR-RX-01 implementation" — IN FORCE (Batch-M §39; AD-4; carried through ECOS-A/B/C/D); any lift is its own separate recorded authority decision
- Post-closure cluster execution/activation/unfencing authority — ungranted (P-S1/P-S2 expired with Batch P); exercise requires separate recorded authority
- XM8 freeze discipline — frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; lockdown census 78F (77 Expected-Freeze-Event + 1 RECORDED `persona_executor.py` P7 drift); no tranche-level refreeze; reconciliation is programme-close owned
- Certified-surface authority requirement for provider-path/transport work (ECOS-D precedent AD-ECOS-D-5-CS-01)
- Deterministic-path byte-identity expectation for transport work (ECOS-D:2 precedent)
- DP-7 provider-validation boundary unchanged — external real-provider execution bounded to remote Ollama `gemma4:12b`
- O-R10 consensus-before-arbitration — BINDING on any arbitration-adjacent work
- HITL-3 five-fixture reference corpus as parse/IR regression sentinel
- Federated six-peer-root shape and frozen API surface
- Protected-area rules: `archive/` always protected; `.fugue/history/` protected post-closure (ECOS-D records protected; this tranche's own records mutable while open); `docs/adr/`, `docs/design/`, `docs/architecture/` approval-gated — this tranche implements from the ADRs but does NOT modify them
- Reserved concerns bound posture claims (inherited unchanged from AD-ECOS-C-CLOSE §RECORDED RESERVATIONS): RegistryHub definitiveness residuals; usage-share/production-population; identity-retirement; identity-correlation; Trait Request → Identity Outcome classified-not-formalised; Blueprint Status = Undefined Domain Concept (U-C5-1, Authority Reserved) — no artefact assumes a blueprint referent

## Authority Context (FM-M3 — informational)

- Recorded at opening from the ECOS-CORE commission Addenda A–E (informational, non-authoritative; converted into rulings CORE-R2…CORE-R5 through normal governance at activation):
  - Addendum A — ADR Compliance Register + per-ADR status model (NOT STARTED → IMPLEMENTING → IMPLEMENTED → VALIDATED → ACCEPTED FOR OPERATIONAL USE); progression requires evidence, never assertion.
  - Addendum B — mandatory ADR Validation Matrix: unit / integration / golden / dark all Required for every ADR (ADR-0101…0106); no ADR reaches VALIDATED without complete coverage.
  - Addendum C — per-ADR acceptance criteria defined independently of implementation (what success looks like, how measured, how demonstrated).
  - Addendum D — four validation question sets per ADR (component behaviour, system interaction, expected behaviour, failure behaviour).
  - Addendum E — programme-completion constraint: ECOS-CORE closes only when all six ADRs are implemented and validated through recorded evidence — not merely because a plugin framework was built.
- No additional authority context was supplied beyond the commission text.

## Transition Confidence

Score: 60 (MEDIUM)
Reason: evidence-derived arithmetic per the tranche-opening signal table — explicit predecessor closure + ratification evidence +15; verbatim authority grants complete (A2 + A3; A1 none required) +10; entry preconditions MET/resolved +15; consistent lineage (commission ↔ ECOS-D closure ↔ tranche map ↔ registry refresh 10) +10; startup state agrees with repository signals (documented substitution, current 2026-11-04) +10; no Tier-1 successor charter (TIER-3 provenance) −10. Total 60. Above the 30 floor; no hard-stop condition fired (no unlifted pause names this tranche; no unresolved precondition remains). The opening-plan estimate of 70–75 was optimistic against the strict signal table; 60 is recorded honestly.