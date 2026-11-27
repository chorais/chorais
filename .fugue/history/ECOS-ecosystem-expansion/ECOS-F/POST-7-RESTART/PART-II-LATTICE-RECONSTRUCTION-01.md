# PART-II-LATTICE-RECONSTRUCTION-01
## ECOS-F Part-II Tranche Lattice Reconstruction — ECOS-F:POST-7-RESTART (Phase 2)

> Tranche: ECOS-F:POST-7-RESTART · Commission: RESTART-ECOS-01 · Date: 2026-11-27
> Status: FILED — authoritative reconstruction of the intended objectives of
> ECOS-F:8..ECOS-F:13 from all surviving programme records.
> Classification discipline: the **ratified** planning baseline is
> ECOS-F-P-01 (D-1/D-2). The BRIEF and PCSA are **interpretive/
> recommendation artefacts, not authority direction** and are labelled as
> such wherever consumed. Nothing here opens a tranche or authorises work.

---

## 1. Source provenance

| Source | Status | Locator |
|---|---|---|
| ECOS-F-P-01 acceptance determination & programme-definition ratification | **RATIFIED — authority baseline** (D-1 tranche table; D-2 milestones) | `ECOS-F/ECOS-F-P-01-acceptance-determination-and-programme-definition-ratification.md` |
| ECOS-F Authority Brief — Remaining Programme Interpretation | **INTERPRETIVE — not authority direction** (self-declared; effective only when incorporated into future charters) | `ECOS-F/ECOS-F-authority-brief-remaining-programme-interpretation.md` (BRIEF) |
| ECOS-F post-closure strategic assessment | **INTERPRETIVE — pre-:7** (PCSA; OP-1..OP-16 catalogued absent/deferred) | `ECOS-F/ECOS-F-post-closure-strategic-assessment.md` |
| ECOS-F:7 closure record | **CLOSED — historical, binding for what it records** (RE-EVALUATE deferral; successor posture) | `Tranche-7-Knowledge-Execution-Determinations/closure-record.md` (CR) |
| ECOS-F ACA-11 (lattice feasibility / external concepts) | **EXECUTED REVIEW** (provider framework unowned — F9-FC6) | `ECOS-F/ECOS-F-ACA-11-lattice-feasibility-external-concepts-future-capability-review.md` |
| ECOS-F-P-01 DECOR | **RATIFIED** (P-EXT-01..03; P-OPP-04 — F:12 optional) | `ECOS-F-P-02...` DECOR estate; DORM §Governance position |
| Dormant successor topology | **RECORDED — NOT OPENED** | `ECOS-ecosystem-expansion/programme-map.md` §3 |

## 2. Reconstructed tranche ladder

Per P-01 D-1 (ratified) and D-2 (milestones):

| Tranche | Recognised purpose (P-01 D-1) | Milestone | Certification posture |
|---|---|---|---|
| ECOS-F:8 | Understanding Services | M-6 Understanding realised | continuation of CP-4 floor |
| ECOS-F:9 | Runtime & Lifecycle Services | M-7 Runtime operational | continuation |
| ECOS-F:10 | Platform Surfaces | M-8 Platform consumable | continuation |
| ECOS-F:11 | Advanced Repository Capabilities | — (feeds M-9) | continuation |
| ECOS-F:12 | Deferred / Pause-Lifted Capabilities (Conditional) | — | conditional |
| ECOS-F:13 | Integration, Hardening & Certification | M-9 ECOS-F complete | **CP-F** programme certification |

Insertion of ECOS-F:POST-7-RESTART (this tranche) precedes F:8 and
renumbers nothing.

## 3. Per-tranche reconstruction

### ECOS-F:8 — Understanding Services

- **Intended objective** (BRIEF Track 1, L150–193; P-01 D-1): first tranche
  producing **Understanding Artefacts** rather than Records/Discoveries/
  Queries; positions IA-05, B-10, R-2; produces the system's understanding
  capability on top of the certified discovery/query substrate.
- **Dependencies**: ECOS-F:7 (knowledge execution baseline); discovery & query
  surfaces (ECOS-F:6); Store seam; trust consumption (CP4-C3).
- **Closure criteria** (reconstructed): understanding artefact class exists,
  deterministic, provenance-carried, grant-free; M-6 achieved; tranche
  certification pass; independent validation.
- **Architecture assumptions embedded at planning time**: discovery/query
  runtime as realised in ECOS-F:6 is the discovery substrate; store-seam
  admission policy governs any new artefact ingestion; TRUST-USE-DECISION
  is the trust model; Register Revision 11 surfaces.
- **Operational assumptions**: understanding provider framework owned
  somewhere in ECOS-F (later found unowned — F9-FC6, ACA-11); narrow
  charter boundaries advised (BRIEF watch item: understanding is the
  highest programme-risk capability); Deterministic Replay and Engram
  Boundaries closure-critical (BRIEF L162–182).

### ECOS-F:9 — Runtime & Lifecycle Services

- **Intended objective** (BRIEF Track 2, L195–224; CR L115–116): runtime
  services, lifecycle services, stimulus, projections, scheduling,
  distributed discovery, operational execution; **RE-EVALUATE execution
  machinery deliberately deferred from ECOS-F:7:3** — the only concrete
  work item explicitly owed by a closed tranche to a named successor.
- **Dependencies**: ECOS-F:8 (understanding inputs into re-evaluation);
  assessment/determination runtime (:7); Store seam; discovery.
- **Closure criteria**: RE-EVALUATE engine executable; lifecycle machinery
  (stimulus, scheduling, projections) operational; M-7 achieved.
- **Architecture assumptions**: runtime/deployment architecture deferred
  (ADR-0115 N:3; F10-OQ3) — no governed execution pathway assumed to exist;
  distributed discovery in scope; ADR-0101..0106-era runtime posture.
- **Operational assumptions**: acceptance boundaries must be explicit
  (BRIEF watch item: runtime attracts adjacent responsibilities; scope
  aggregation risk high).

### ECOS-F:10 — Platform Surfaces

- **Intended objective** (BRIEF Track 2, L226–261): configuration,
  deployment, platform shape, topology invariance, authentication, secrets,
  external surfaces, packaging — the transition of Lattice "from a Knowledge
  Capability to a Deployable Platform" (BRIEF L243–252).
- **Dependencies**: ECOS-F:9 (runtime); platform decisions estate
  (ECOS-F/platform-decisions/); external-surface posture.
- **Closure criteria**: platform consumable (M-8); configuration/deployment/
  auth/secrets/packaging posture recorded and governed; operator surfaces
  production-grade.
- **Architecture assumptions**: no deployable-platform runtime exists yet;
  external surfaces to be built; topology invariance inherited from the
  provider architecture.
- **Operational assumptions**: authentication, secrets and deployment are
  **governance-significant authority** and "should not be silently absorbed
  into implementation scope" (BRIEF L257–261 watch item); external delivery
  authority-reserved (FC-2, post-closure routing).

### ECOS-F:11 — Advanced Repository Capabilities

- **Intended objective** (BRIEF Track 3, L263–294): OP-1, OP-2, OP-4, OP-5
  plus general enumeration, registry mode, repository operations —
  "the Repository Operations Authority for the entire platform" (BRIEF
  L283–288; C7 EX-5/6/7).
- **Dependencies**: ECOS-F:4 (domain model), Store seam, register estate.
- **Closure criteria**: OP-family operations realised on the certified
  Store seam; repository-operations authority posture recorded.
- **Architecture assumptions**: persistence provider set stable (Filesystem/
  SQLite/PostgreSQL); "new semantics cost fixtures, not providers" (PCSA
  L412–414); OP-1..OP-16 absent and non-implied by prior floors (PCSA
  L128–142).
- **Operational assumptions**: BRIEF watch item — F:11 may become
  disproportionately important relative to its roadmap weight; scope
  concentration to be reassessed at readiness review.

### ECOS-F:12 — Deferred / Pause-Lifted Capabilities (Conditional)

- **Intended objective** (BRIEF Track 4, L296–344; P-OPP-04): concurrency,
  sharding, snapshot runtime, identity, B-13 — materialises **only on
  recorded pause lift** (DECOR P-EXT-03; thirteen standing pauses).
- **Dependencies**: pause-lift authority acts; the tranche(s) whose
  capabilities the lifted pauses gate.
- **Closure criteria**: conditional — materialises or is formally skipped
  (P-OPP-04 permits ECOS-F completion without it).
- **Architecture assumptions**: none fixed — capability set defined by the
  pause texts, not by planning.
- **Operational assumptions**: "Conditionally Activated, not Probably Never
  Needed" (BRIEF L332–344); future authority decisions determine whether
  this tranche materialises.

### ECOS-F:13 — Integration, Hardening & Certification

- **Intended objective** (BRIEF Track 5, L346–380): cross-family
  integration, whole-register conformance, **CP-F** programme
  certification, programme repository truth, final validation, programme
  completion — "Programme-Level Proof ... that all previous tranche claims
  remain true simultaneously" (BRIEF L368–380).
- **Dependencies**: all prior ECOS-F tranches (convergent).
- **Closure criteria**: CP-F achieved and validated; M-9 ECOS-F complete;
  programme completion act.
- **Architecture assumptions**: conformance machinery internal to ECOS-F;
  register revisions 11-era.
- **Operational assumptions**: structurally analogous to F:5:V-01/F:6:V-01
  but elevated to programme scale.

## 4. Lattice shape (reconstructed, per BRIEF consolidated interpretation)

```text
Capability Track    F:7 Knowledge Execution   (CLOSED)
                    F:8 Understanding Services
Runtime/Platform    F:9 Runtime & Lifecycle
                    F:10 Platform Surfaces
Repository Track    F:11 Repository Operations
Conditional Track   F:12 Deferred Capability        (pause-gated)
Completion Track    F:13 Integration & Certification → CP-F
```

BRIEF strategic interpretation (interpretive): ECOS-F:1–6 proved Structure /
Semantics / Discovery / Query; ECOS-F:7–13 prove Evolution / Understanding /
Runtime / Operations / Platformisation / Programme Integration — "the
transformation of a certified knowledge engine into a certified operational
knowledge platform."

## 5. Reconstruction notes and caveats

1. **Planning provenance split.** P-01 D-1/D-2 is the only ratified element.
   All per-tranche detail above (scope texture, watch items, closure
   criteria phrasing) derives from the BRIEF/PCSA/CR and is labelled
   interpretive. Successor charters must treat the BRIEF as evidence, not
   mandate (RBRIEF §7 red flag: projections are planning baselines, not
   live work items).
2. **All architecture assumptions were written before the certified corpus.**
   Every assumption in §3 predates ADR-0151..0159 and D-CON-1/2/3; Phase 3
   (recorded in `TRANCHE-REFORMULATION-01.md` §2) classifies each tranche
   against the certified architecture; Phase 4 records the three formal
   doctrine contacts (ECOS-CON-ADM-01, ECOS-CON-DIS-01, ECOS-CON-TRUST-01).
3. **No tranche is opened by this reconstruction.** F:8..F:13 remain NOT
   OPENED with no charters of record; reformulated scopes are produced in
   `TRANCHE-REFORMULATION-01.md` as Authority-ready drafts, not mandates.

*End of PART-II-LATTICE-RECONSTRUCTION-01.*
