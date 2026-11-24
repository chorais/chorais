# Initial Decor — DEMO-ALIGNMENT

**Generated:** 2026-11-23 (fugue-startup, programme-state mode)
**State promotion notice:** this is a working-state artefact in the programme state domain
(ADR-GOV-CLARIFICATION-01). It is not automatically the authoritative programme record; where
repository conventions require it, tranche-specific copies are promoted into programme-record
locations (history root / tranche DECOR) by the skill that owns that act.

---

# Repository

**Chorais** — multi-repo workspace (`chorais` · `fugue` · `lattice`); governance root and all
programme records live under `chorais/.fugue/`.

# Current Initiative

**DEMO-ALIGNMENT** — Demonstration Alignment Programme. OPEN · INTER-TRANCHE (opened
2026-11-23; Authority Programme-Open Act recorded verbatim in
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md`). No tranche active;
`DEMO-AL:1` opening is authorised and pending.

## Programme Context

- **Purpose:** prove that the capability demonstrated by ALPHA-DEMO is truthful, coherent,
  governable, and externally defensible — "the demonstration no longer depends on explanation."
  Not a feature, expansion, or general-debt programme.
- **Outcomes (O-1…O-6):** Single Operator Origin · Truthful Surfaces · Real Runtime Pathways ·
  Demonstrable Recovered Capability · Narrative Alignment · Demonstration Provenance Integrity.
- **Completion model:** CC-1…CC-7, all UNSATISFIED at open; CC-7 requires an
  independent-observer defensibility review.
- **Principles:** DA-P1 Demonstrations Must Be Truth (governing) · DA-P2 AP-1 Inherited ·
  DA-P3 Additive Baseline Discipline · DA-P4 No Explanation Dependency.
- **Inherited constraints (register §B, carried unlifted):** ADR-RX-01 standing pause;
  post-closure cluster activation requires separate authority; O-R10 consensus-before-arbitration;
  DP-7 provider-validation claim boundary; XM8 freeze discipline; HITL-3 sentinels; thirteen
  ECOS-F standing pauses (Lattice DF-B/DF-C uncommissioned per ADR-0142 AD-05); protected areas
  unchanged.
- **Inherited obligations (register §A, by reference):** A1 sutarti cross-node stubs (§6-controlled),
  A2 suite-green concern, A3 XM8 E3 re-freeze — destinations unchanged; no silent absorption.

# Current Tranche

None active. **DEMO-AL:1 Surface Alignment** is next (canonical identifier per AD-DA-03;
former `DEMO-ALIGNMENT:1` notation retained as provenance). Opening is authorised by recorded
authority: "FOLLOWING QUALITY REVIEW: OPEN DEMO-AL:1 without further architectural prerequisites"
(2026-11-23), with the former CAND-0146 precondition resolved by AD-DA-01
(pre-promotion execution authority; promotion itself NOT authorised).

**Pending tranche-open detail (unresolved):** tranche record directory naming — ALPHA-DEMO used
colon-free `ALPHA-01`-style directories; canonical IDs are `DEMO-AL:1`. Confirm with authority
(`DEMO-AL:1` with colon vs `DEMO-AL-1` on disk) at the tranche-open interview before creating
directories.

# Architectural Priorities

From `fugue-config.yaml` architecture locations: `docs/architecture/` (priority 1,
structural-intent) · `docs/design/` (priority 1) · `docs/adr/` (priority 1,
architecture-decision-records) · `governance/` (priority 2, operating-constraints) · `spec/`
(priority 3, language-and-behavioural-requirements).

Active architecture work: **CAND-0146** — Operator Surface Consolidation and Demonstration
Truthfulness (D1), quality review PASS (45/50, DR-01 PASS, zero anti-patterns), staged at
`.fugue/work/adr-candidates/`; promotion deferred to evidence-time (adr-determine deferred by
authority). Implementation authorised by AD-DA-01.

# Governance Priorities

- AD-DA-02 baseline freeze: ALPHA-DEMO Closure State + Programme Open State; admission rule
  (Truthfulness Correction / Alignment Correction / Readiness Improvement / Defect Remediation /
  Evidence Generation / Governance Preservation only); priority Truthfulness > Governance >
  Evidence > Readiness > Convenience.
- Governance-core evidence discipline, anti-hallucination rules, record-class model, and
  precedence apply to all artefact generation.
- Registry discrepancy noted (see Open Decisions): `.fugue/programmes/INDEX.md` lacks a
  DEMO-ALIGNMENT row; registry is derived state, never authoritative.

# Open Decisions

1. **CAND-0146 promotion** — deferred to evidence-time per authority; adr-determine explicitly
   deferred until DEMO-AL:1 evidence exists. Do not re-run.
2. **Narrative audit** — deferred to DEMO-AL:2 (debt register C11); not commissioned now.
3. **Tranche directory naming** — `DEMO-AL:1` (colon) vs `DEMO-AL-1` on disk; resolve at
   tranche-open interview (see Current Tranche above).
4. **Registry refresh** — propose adding the DEMO-ALIGNMENT row to
   `.fugue/programmes/INDEX.md` in the briefing; registry is never self-healed by startup.
5. **Deferred ALPHA-DEMO destinations** — A1/A2/A3 unchanged; any touch requires explicit
   recorded re-route.

# Active Risks

From programme debt register §C (seeded findings; catalogued, not commissioned):

- **Truthfulness violations** — C1 fabricated routes on the authenticated chorais-web surface
  (`chorais/web/routes/runtime.py:51–56,117–153,179–183`); C2 `security/csrf.py` literal
  `"token"`; C6 unmounted certification endpoints returning fabricated success.
- **Misalignments** — C3 dual operator HTTP surfaces with divergent security posture (sutarti
  unauthenticated; open `/api/shutdown` + `/api/cluster/proxy`); C8 RBAC string drift
  (three vocabulary families); C12 ADR-0081 boundary clause vs recorded practice.
- **Debt** — C4 triplicated CSRF/session-fingerprint/dual-RBAC/multiple rate-limit strategies
  (~117 call sites); C5 ~7,700 LOC dead in `chorais/web`; C9 Docker entrypoint defect;
  C10 `/api/presence/cluster` double registration.
- **Wire-time defects held for DEMO-AL:4** — C7 chaos metadata/NameError/route gaps.
- **Governance risks** — ADR-RX-01 standing pause unlifted; XM8 freeze discipline binding;
  baseline freeze (AD-DA-02) default-deny for out-of-category work.

# Execution Rules

- Read architecture before implementation (`docs/architecture/`, `docs/design/`, `docs/adr/`).
- Respect protected areas: `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required;
  `archive/` always protected.
- Preserve tranche boundaries; session outputs belong to the active tranche.
- Do not invent requirements; derive from recorded evidence (anti-hallucination rules 5–8).
- Do not modify archives, ratified records, or protected architectural artefacts.
- Authority acts are recorded verbatim from the user; never invented.
- Consolidation standing rule (CAND-0146 D3/D7): additive migration — add, validate, burn-in,
  retire; unneeded routes are "not ported", never deleted first.

# Working Recommendations

Guidance only — no implementation plans generated here.

1. Complete the pending `fugue-tranche-open` for DEMO-AL:1 (verification → interview → DECOR →
   promotion → open report), recording the opening authorisation and AD-DA-01 as A2 evidence.
2. Resolve the tranche directory-naming question (`DEMO-AL:1` vs `DEMO-AL-1`) at the interview.
3. Begin DEMO-AL:1 execution against CAND-0146 P1 (auth plane into sutarti) → P2 (unified
   security policy module) → P3 (enforcer-only RBAC + vocabulary map), then P6 burn-in / P7
   retirement, with P5 not-ported rule applied at port time.
4. Propose registry refresh for `.fugue/programmes/INDEX.md` (DEMO-ALIGNMENT row absent).
5. Operational precheck before runtime work: sutarti on :8377, presence build pipeline.

---

*End of Initial Decor. Working-state artefact — promotion into programme-record locations occurs
via the skill that owns the relevant authority act.*
