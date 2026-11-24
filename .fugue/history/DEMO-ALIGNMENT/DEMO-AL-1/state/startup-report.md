# DEMO-ALIGNMENT — Startup Report

**Generated:** 2026-11-23 (fugue-startup v1.3, programme-state mode — programme governance
artefacts present, authoritative; no compatibility-mode reconstruction required)

## Summary

DEMO-ALIGNMENT is OPEN · INTER-TRANCHE, opened 2026-11-23 under a recorded Authority
Programme-Open Act, within the successor frame recorded by the ALPHA-DEMO Programme Closure Act
(ALPHA-DEMO CLOSED · COMPLETE · SUCCESS, 2026-11-23). The programme's purpose is to prove that
the demonstrated capability is truthful, coherent, governable, and externally defensible —
"the demonstration no longer depends on explanation." No tranche is active. DEMO-AL:1 (Surface
Alignment) opening is authorised by recorded authority and awaits the `fugue-tranche-open`
procedure. Three authority determinations are in force: AD-DA-01 (pre-promotion execution of
CAND-0146 work packages authorised; ADR promotion NOT authorised), AD-DA-02 (demonstration
baseline frozen; work-package admission rule), AD-DA-03 (canonical tranche identifiers
`DEMO-AL:1…N`).

## Evidence Sources

- `.fugue/state/DEMO-ALIGNMENT/` — programme-inputs.md, programme-open-report.md, tranche-map.md
- `.fugue/history/DEMO-ALIGNMENT/` — AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md,
  AUTHORITY-AD-DA-01-PRE-PROMOTION-EXECUTION.md, AUTHORITY-AD-DA-02-BASELINE-FREEZE.md,
  AUTHORITY-AD-DA-03-CANONICAL-TRANCHE-IDS.md, programme-charter.md,
  programme-completion-model.md, programme-debt-register.md, programme-map.md
- `.fugue/work/adr-candidates/` — CAND-0146 revision D1 candidate + quality-review sidecar
  (PASS, 45/50, DR-01 PASS, zero anti-patterns) + analysis package
- `.fugue/fugue-config.yaml` (architecture priorities, protected areas), codebase-guide,
  repository-map
- `.fugue/programmes/INDEX.md` (registry consult, FM-M5-APPLICATION-02)
- Absence checks: no `active-tranche.md` anywhere (no active-tranche contradiction); no
  `programme-dormancy.md` in the DEMO-ALIGNMENT state domain (not dormant); no
  `.fugue/history/DEMO-ALIGNMENT/DEMO-AL:1/` directory (no record conflict)

## Current Initiative

**DEMO-ALIGNMENT — OPEN · INTER-TRANCHE.**

Rationale: the programme's state domain contains a complete programme-open artefact set with a
verbatim chartering authority act; no dormancy marker exists; no active-tranche record exists.
Per FM-M5-APPLICATION-02 the registry is consulted but never authoritative: `.fugue/programmes/
INDEX.md` has **no DEMO-ALIGNMENT row** (derived-state discrepancy — report and propose refresh;
do not self-heal; never treat as evidence against observed state). Registry discloses no other
programme in an active posture: ALPHA-DEMO is CLOSED; ECOS is DORMANT. Contradiction check:
none.

## Current Tranche

**None active. DEMO-AL:1 Surface Alignment is next and authorised.**

Rationale: the operational tranche map shows DEMO-AL:1…:5 all NOT OPENED; programme map records
"No tranches opened yet". Opening authority is recorded verbatim (2026-11-23): *"FOLLOWING
QUALITY REVIEW: OPEN DEMO-AL:1 without further architectural prerequisites."* The former opening
precondition (CAND-0146 disposition before DEMO-AL:1) is satisfied by AD-DA-01 (pre-promotion
execution authority; promotion itself remains an external authority act; adr-determine deferred
by authority until evidence exists). Tranche lifecycle state: INTER-TRANCHE at programme level —
not inferred as ACTIVE; activation happens only through `fugue-tranche-open`.

## Open Decisions

1. **CAND-0146 promotion** — deferred to evidence-time (authority); quality review complete;
   implementation authorised via AD-DA-01.
2. **Narrative audit** — deferred to DEMO-AL:2 (debt register C11).
3. **Tranche record directory naming** — canonical IDs use colons (`DEMO-AL:1`); ALPHA-DEMO
   used colon-free directories (`ALPHA-01` style). Disk naming (`DEMO-AL:1` vs `DEMO-AL-1`)
   must be confirmed with authority at the tranche-open interview before directories are created.
4. **Registry refresh** — DEMO-ALIGNMENT row absent from `INDEX.md`; propose refresh in briefing.
5. **Deferred ALPHA-DEMO destinations** — §A rows A1–A3 unchanged; any touch requires explicit
   recorded re-route (no silent absorption).

## Risks

Observable, from programme debt register §C (catalogued, not commissioned):

- **Truthfulness Violations:** C1 fabricated routes on the authenticated chorais-web surface;
  C2 `security/csrf.py` returns literal `"token"`; C6 unmounted certification endpoints
  returning fabricated success. A truthfulness violation is never reclassified as generic debt.
- **Misalignments:** C3 dual operator HTTP surfaces with divergent security posture (sutarti
  unauthenticated; open `/api/shutdown`, `/api/cluster/proxy`); C8 RBAC string drift across
  three vocabulary families; C12 ADR-0081 boundary clause vs recorded practice.
- **Debt:** C4 triplicated CSRF / triple session-fingerprint / dual-RBAC (~117 call sites) /
  multiple rate-limit strategies; C5 ~7,700 LOC dead in `chorais/web`; C9 Docker entrypoint
  defect; C10 `/api/presence/cluster` double registration; nothing calls
  `set_current_mesh_topology()`.
- **Gaps held for DEMO-AL:4:** C7 chaos wire-time defects (metadata shape mismatch, NameError
  wrappers, missing UI-called routes).
- **Governance posture:** ADR-RX-01 standing pause unlifted; XM8 freeze discipline binding;
  HITL-3 sentinels; AD-DA-02 baseline freeze default-deny for out-of-category work;
  protected areas unchanged (`docs/adr/`, `docs/design/`, `docs/architecture/` approval-required;
  `archive/` always protected).

## Confidence

**HIGH (~85/100).**

Basis: explicit, complete programme-open artefact set with verbatim authority acts (multiple
corroborating sources +10); consistent chronology — ALPHA-DEMO closure → successor frame →
programme open → authority determinations → quality review → opening directive (+10); explicit
state domain with no contradicting live state (+10). Deductions: missing session log for the new
programme (−10); missing reconciliation evidence (none exists yet — no closed tranche; −10);
registry row absent (not scored as "conflicting references" — the registry is derived state and
its staleness is recorded as a discrepancy, not treated as evidence against the state domain).

Uncertainties: (a) tranche directory naming on disk (colon legality is fine on macOS, but repo
convention has been colon-free) — resolved at interview; (b) registry freshness — recorded, not
blocking; (c) precise CAND-0146 phase-to-work-package mapping within DEMO-AL:1 is set by the
tranche-open DECOR, not by this report.

Startup does not create or redefine programme objectives, topology, or completion criteria —
those belong to programme-open and are consumed here as authoritative.

---

*End of startup report. Working-state artefact in the programme state domain.*
