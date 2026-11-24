# DEMO-ALIGNMENT — Programme Debt Register

**Programme:** DEMO-ALIGNMENT · OPEN
**Source:** Discovery artefact `.fugue/state/DEMO-ALIGNMENT/programme-inputs.md` (2026-11-23);
Authority act `AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md` §Debt Register Guidance.

## Disposition Rule

**Baseline control (AD-DA-02, 2026-11-23):** the DEMO-ALIGNMENT baseline is frozen — ALPHA-DEMO
Closure State + Programme Open State. Work packages are admissible only as Truthfulness
Correction, Alignment Correction, Readiness Improvement, Defect Remediation, Evidence Generation,
or Governance Preservation; new features, platform expansion, speculative capability, research,
architecture experimentation, and convenience refactoring are excluded by default unless
separately authorised. Priority order on conflict: Truthfulness > Governance > Evidence >
Readiness > Convenience. Every accepted work package must trace to an approved programme
objective.

**Tranche identifiers (AD-DA-03, 2026-11-23):** canonical `DEMO-AL:X`; former `DEMO-ALIGNMENT:X`
notation retained as historical provenance.

This register catalogues; it dispositions nothing. Every row carries its recorded source and a
category from the authority-mandated taxonomy:

> **Misalignment · Gap · Debt · Risk · Narrative Weakness · Truthfulness Violation**

Categories remain separate. **A truthfulness violation is not merely technical debt** and is
never reclassified downward. Rows are dispositioned only by recorded authority acts (tranche
rulings, closure determinations, or explicit authority determinations). No row is silently
absorbed into tranche scope.

## §A — Inherited Items (adjacent; carried by reference, destinations unchanged)

| # | Item | Category | Source (recorded) | Destination |
|---|---|---|---|---|
| A1 | Sutarti cross-node networking stubs — `join_mesh` records peers without HTTP (`sutarti/runtime/core.py:346–357`); `/api/registry/merge` canned response (`sutarti/web/api.py:226–236`); `MeshPropagation.merge_peer_snapshot` itself a stub (ALPHA-01 correction) | Gap | ALPHA-DEMO debt register §A2 (dispositioned 2026-11-22, ALPHA-01 assessment §6) | Unchanged: §6-controlled implementation / future activation — re-route by authority only if :1/:4 topology work requires it |
| A2 | Suite-green concern — 18,929 collected tests not green at HITL-3 exit; R2/R3 residuals ratified as recorded drift, owners unchanged | Risk | ALPHA-DEMO debt register §A3 | Unchanged: Batch-M legacy (R2) / verification-suite authority (R3) |
| A3 | XM8 hash reconciliation (E3) — six drifted files; remediation deferred to programme closure | Debt | ALPHA-DEMO debt register §A4 | Unchanged: ECOS programme closure re-freeze (Expected Freeze Event) |

## §B — Constraints In Force (binding on all DEMO-ALIGNMENT work)

| # | Constraint | Source |
|---|---|---|
| B1 | ADR-RX-01 standing pause — no implementation; lift is its own authority act | ALPHA-DEMO debt register §B1 (orig. ECOS §C1) |
| B2 | Post-closure cluster execution/activation + unfencing requires separate recorded authority | ALPHA-DEMO debt register §B2 (orig. ECOS §C2) |
| B3 | O-R10 consensus-before-arbitration — binding on any arbitration wiring | ALPHA-DEMO debt register §B3 (orig. ECOS §C4) |
| B4 | DP-7 provider-validation claim boundary — governs any provider-claim demonstration work | ALPHA-DEMO debt register §B4 (orig. ECOS §A2) |
| B5 | XM8 freeze discipline — pinned changes break loudly; authority-owned re-freeze | ALPHA-DEMO debt register §B5 (orig. ECOS §C5) |
| B6 | HITL-3 reference corpus sentinels (5 parse/IR regression sentinels) — breakage is loud intended signal | ALPHA-DEMO debt register §B6 (orig. ECOS §C6) |
| B7 | Protected areas — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required; `archive/` always protected | `.fugue/fugue-config.yaml` `protected:` |
| B8 | Thirteen ECOS-F standing pauses carried unlifted; Lattice DF-B/DF-C uncommissioned (ADR-0142 AD-05) | ALPHA-DEMO debt register §B8 |
| B9 | AP-6 additive baseline discipline; certification evidence additive-only; historical records never edited | ALPHA-DEMO charter AD-A1; this programme DA-P3 |

## §C — Programme Findings (seeded from the 2026-11-23 surface investigation)

Evidence base: `.fugue/work/adr-candidates/CAND-0146-operator-surface-consolidation-analysis-package.md`
(locators recorded at the 2026-11-23 baseline). Rows admitted to tranche :1 scope require a
tranche-opening ruling; seeding here catalogues, it does not commission.

| # | Finding | Category | Candidate tranche |
|---|---|---|---|
| C1 | Fabricated routes mounted on the authenticated surface — `chorais/web/routes/runtime.py:51–56,117–153,179–183` (hardcoded confidence `0.95`, placeholder trace ids) | Truthfulness Violation | DEMO-AL:1 (not ported per CAND-0146 P5) |
| C2 | `security/csrf.py` returns literal `"token"` (hazard; zero importers) | Truthfulness Violation | DEMO-AL:1 (not ported) |
| C3 | Dual operator HTTP surfaces with divergent security postures; sutarti unauthenticated with open `/api/shutdown` + `/api/cluster/proxy` (`sutarti/web/api.py:285–288`) | Misalignment | DEMO-AL:1 |
| C4 | Triplicated CSRF / triple session-fingerprint / dual-RBAC signature drift (~117 call sites) / multiple rate-limit strategies | Debt | DEMO-AL:1 (P2/P3) |
| C5 | ~7,700 LOC dead in `chorais/web` production path (unmounted mesh 3,251 LOC, plugins, routing ×2, telemetry, unmounted security stack) | Debt | DEMO-AL:1 (P7 retirement) |
| C6 | Unmounted certification endpoints returning fabricated success (`performance/certification_endpoints.py` `/load/test`, `/stress/test`, `/distributed/metrics`) | Truthfulness Violation | DEMO-AL:1 (not ported) |
| C7 | Chaos wire-time defects — metadata shape mismatch (`engine.py:142` vs `runtime/chaos/telemetry.py:130–138`), broken wrappers raising `NameError` (`chaos_endpoints.py:443–457`), UI-called routes absent (`GET /api/mesh/chaos/events`, `WS /api/chaos/events` unmounted) | Gap | DEMO-AL:4 |
| C8 | RBAC string drift across mesh routers (`"MONITOR"` / `"read"` / `"mesh:telemetry:read"`) — third vocabulary family in Presence (`viewer|operator|admin`) | Misalignment | DEMO-AL:1 (P3 vocabulary map) |
| C9 | Docker entrypoint defect — `uvicorn chorais.web.app:app` references nonexistent module-level `app` | Debt | DEMO-AL:1 (P7) |
| C10 | `/api/presence/cluster` registered twice in sutarti (`api.py:523`, `:767`); nothing calls `set_current_mesh_topology()` in production | Debt | DEMO-AL:1 / DEMO-AL:4 |
| C11 | Fabricated `story` twin on chorais web; residual narrative beats unverifiable pending the narrative audit | Narrative Weakness | DEMO-AL:2 — RESOLVED 2026-11-24: story twin ARCHIVE FINAL (Q2 ruling, atomic D6 archive incl. coupled test; export surface routed to AL:4 intake); all 70 narrative beats dispositioned (register PROVE 33/SHOW 9/EXPLAIN 18/DEFER 7/REMOVE 3); closure AD-DEMO-AL2-CLOSURE-01. Residual: story-mode export surface remains an AL:4 intake candidate (SUCCESSOR_INPUTS SI-4) |
| C12 | ADR-0081 boundary clause ("runtime-distributed only, contract-consumptive") vs recorded single-operator-origin practice | Misalignment | DEMO-AL:1 — resolved by CAND-0146 at promotion |

## §D — Forward Expectations Consumed by Reference

- Deferred ALPHA-DEMO destinations unchanged (§A above) — no silent absorption.
- ADR-0081 amendment recorded at CAND-0146 promotion (external authority act).
- Successor (external demonstration delivery) reserved to a recorded authority act.

*End of register. This register catalogues; it dispositions nothing.*
