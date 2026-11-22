# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/session-log.md`

```text
Status: ACTIVE
Tranche: ECOS-F:2
Megatranche/Branch: ECOS (ECOS-ecosystem-expansion)
Formal name: ECOS-F:2 — Persistence Portability & Provider Validation
Opened: 2026-11-19
DECOR anchor: DECOR-ECOS.8 (ECOS-F:2 Activation)
Charter provenance: charter-of-record ASSEMBLED 2026-11-19 under ECOS-F:2:0
  Planning & Charter Assembly Commission —
  ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/ECOS-F-2-charter.md
  (work units ECOS-F:2:1..2:6; milestone ECOS-F:2:M-01; success criteria
  SC-1..SC-9 superseding the DECOR interim exit posture; inheritance
  dispositions §9; register expansion DEFERRED; rulings E2-R1..E2-R4
  proposed for confirmation at implementation commissioning). No work-unit
  execution authorised — implementation commissioning requires separate
  authority (ECOS-F:2:0 Explicit Constraint)
Methodology: canonical FM-M2 identifiers — work units ECOS-F:2:N,
  milestones ECOS-F:2:M-N (TA-11 D-6; colon three-level form made
  canonical by the FM-M2 Tranche Identity & Work Unit Naming
  Clarification 2026-11-19, which supersedes the transitional
  ECOS-F-2:N hyphen form); global WP-style numbering prohibited
Predecessor: ECOS-F:1 (Tranche A) — CLOSED WITH CONDITIONS 2026-11-19,
  SUCCESSFUL; evidence: .fugue/state/ecos/prior-tranche.md;
  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-A/
  (TA-09/TA-09A/TA-10; reconciliation-report.md)
Location (programme records): .fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/
Results location: .fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/results/
  (results-capture discipline IC-5 applies from first execution)

Dated update 2026-11-19 (ECOS-F:2:1 commission + execution):
  rulings E2-R1..E2-R4 CONFIRMED at the ECOS-F:2:1 commission (verbatim
  record ECOS-F-2-1-provider-conformance-harness-equivalence-
  specification-commission.md; charter §8 dated addendum appended).
  ECOS-F:2:1 EXECUTED — provider conformance harness + equivalence
  specification delivered; filesystem baseline certified through the
  harness (11/11 PASS); execution record 20/20 AC MET
  (ECOS-F-2-1-execution-record.md); IC-5 results artefacts captured;
  ECOS-F:2:2 (SQLite) NOT commissioned — awaits separate authority
  (E2-R2 serial discipline).

Dated update 2026-11-19 (ECOS-F:2:1 disposition): ECOS-F:2:1 ACCEPTED
  as COMPLETE and closed; equivalence specification accepted as the
  tranche provider-certification baseline; filesystem provider accepted
  as certified tranche baseline; E2-R1..E2-R4 re-confirmed active;
  IC-1..IC-4 unchanged; IC-5 compliance recorded successful;
  ECOS-F:2:2 READY FOR COMMISSIONING (readiness ≠ commission —
  separate commission required).

Dated update 2026-11-19 (ECOS-F:2:2 commission + execution): commission
  received including Addendum A (test strata T-1..T-6; AC21..AC28;
  Reasonable Maximum Coverage standard). ECOS-F:2:2 EXECUTED — SQLite
  provider delivered (internal/store/sqlite, schema v1) and certified
  through the conformance harness (11/11 PASS); first portability proof:
  EQUIVALENCE filesystem vs sqlite PASS corpus-wide (agree: true —
  verdict, error class and rule identity per E2-R1); execution record
  28/28 AC MET (ECOS-F-2-2-sqlite-persistence-provider-execution-
  record.md); T-1..T-6 all implemented; IC-5 results artefacts captured;
  docs/providers/sqlite.md + ECOS-F-2-3-HANDOFF.md delivered; E2-R3
  honoured (zero contract changes) and E2-R4 honoured (PostgreSQL not
  implemented, no stubs); ECOS-F:2:3 (PostgreSQL) NOT commissioned —
  awaits separate authority (E2-R2 serial discipline).

Dated update 2026-11-19 (ECOS-F:2:2 disposition): ECOS-F:2:2 ACCEPTED
  as COMPLETE and closed; SQLite provider accepted as a certified
  persistence provider for the scope validated by ECOS-F:2; first
  portability proof RECORDED as achieved (Filesystem ↔ SQLite —
  explicitly limited to that pair, not yet full tranche portability);
  E2-R1..E2-R4 confirmed compliant; testing posture accepted sufficient
  (D-8); IC-1..IC-4 unchanged; IC-5 compliance recorded successful;
  ECOS-F:2:3 READY FOR COMMISSIONING (readiness ≠ commission —
  separate commission required).

Dated update 2026-11-19 (ECOS-F:2:3 commission + execution): commission
  received including the Technical Environment Note (provider-owned,
  reproducible, disposable, non-authoritative test databases). ECOS-F:2:3
  EXECUTED — PostgreSQL provider delivered (internal/store/postgres,
  pgx v5.13.0, schema v1 with BYTEA documents and no wall-clock columns)
  plus a first-class provider-owned certification database lifecycle
  (Provision / ProvisionEphemeral / DropDatabase; lattice_cert_ prefix
  enforced; LATTICE_PG_BASE_DSN override; AC29 bootstrap commands
  documented); conformance harness certified the provider live (11/11
  PASS); second portability proof: CROSS-PROVIDER EQUIVALENCE postgres
  vs filesystem,sqlite PASS corpus-wide (both pairs agree: true —
  verdict, error class and rule identity per E2-R1);
  internal/harness CrossProviderReport multi-baseline primitive and
  cmd/conformance multi-baseline -against extension delivered;
  execution record 30/30 AC MET (ECOS-F-2-3-postgresql-persistence-
  provider-execution-record.md); T-1..T-6 all implemented (17 tests,
  executed live against a real PostgreSQL 15 server); IC-5 results
  artefacts captured; docs/providers/postgres.md + ECOS-F-2-4-HANDOFF.md
  delivered; E2-R3 honoured (zero contract changes) and E2-R4 honoured
  (all three charter-named providers now implemented and certified — no
  stubs remain); ECOS-F:2:4 (Cross-Provider Certification & Equivalence
  Report) NOT commissioned — awaits separate authority (E2-R2 serial
  discipline).

Dated update 2026-11-19 (ECOS-F:2:3 disposition): ECOS-F:2:3 ACCEPTED
  as COMPLETE and closed; PostgreSQL provider accepted as a certified
  persistence provider for the scope validated by ECOS-F:2; second
  portability proof RECORDED as achieved (Filesystem ↔ PostgreSQL AND
  SQLite ↔ PostgreSQL); persistence strategy progressed from
  Architectural Claim to Demonstrated Multi-Provider Capability (D-4,
  full tranche portability subject to ECOS-F:2:4); E2-R1..E2-R4
  confirmed compliant; testing posture accepted sufficient (D-9);
  PostgreSQL test environment SHUT DOWN per D-10 (server is execution
  infrastructure, not authoritative programme state; results artefacts
  and records remain the authoritative evidence base); D-11 STANDING
  REGRESSION DIRECTIVE established (see Standing Directives below);
  IC-1..IC-4 unchanged; IC-5 compliance recorded successful (D-13);
  ECOS-F:2:4 READY FOR COMMISSIONING (D-14 — readiness ≠ commission;
  separate commission required).

Dated update 2026-11-19 (ECOS-F:2:4 commission + execution): commission
  received and recorded verbatim (certification and evidence exercise —
  P-1..P-3, IA-1..IA-10, OP-1..OP-16, A-1..A-10, D-1..D-7, AC1..AC20;
  byte-identity in validation scope). PostgreSQL server started per
  standing directive SD-1 (cross-provider certification is a named
  required use). ECOS-F:2:4 EXECUTED — tranche-wide cross-provider
  certification: fresh full-corpus runs all three providers 11/11 PASS;
  pairwise equivalence machine-measured 3/3 pairs agree: true
  (filesystem ↔ sqlite; filesystem ↔ postgres; sqlite ↔ postgres),
  0 divergences, byte-identity holding for the persisted positive record
  on every provider — E2-R1 COMPLIANT at tranche scope; consolidated
  reports D-1/D-2 captured as derived evidence (derived_from pointers to
  six machine-measured artefacts); architecture characterised and bounded
  (D-3 inventory IA-1..IA-10; D-4 assessment; D-5 outstanding register
  OP-1..OP-16 verbatim — nothing silently implied); D-6 CA-1 handoff
  delivered (docs/providers/ECOS-F-2-5-HANDOFF.md). Verification:
  build/vet/test PASS (postgres suite live); regeneration gate PASS;
  zero contract artefact changes (E2-R3); zero provider/framework code
  changes (AC19, E2-R4). PostgreSQL server stopped after evidence capture
  (SD-1 discipline). Execution record: AC1..AC20 20/20 MET
  (ECOS-F-2-4-cross-provider-certification-equivalence-report-execution-
  record.md). ECOS-F:2:4 NOT closed — awaits authority disposition;
  ECOS-F:2:5 NOT commissioned (E2-R2).

Dated update 2026-11-19 (ECOS-F:2:4 disposition): ECOS-F:2:4 ACCEPTED
  as COMPLETE and closed; tranche-wide cross-provider certification
  outcome ACCEPTED (certified provider set filesystem, sqlite,
  postgres, D-2); equivalence for all three pairs CERTIFIED for the
  generated fixture corpus (D-3 — cross-provider equivalence is no
  longer an assertion, it is certified evidence); persistence
  architecture progressed from Architectural Claim to Certified
  Multi-Provider Capability for the implemented provider set (D-4 —
  limited to implemented providers, implemented interface actions,
  certified corpus; no implication for unimplemented capabilities);
  capability inventory ACCEPTED (D-5, IA-1..IA-10) and outstanding
  capability register ACCEPTED (D-6, OP-1..OP-16 explicitly bounded
  and non-implied) as the current authoritative statements of
  implemented vs absent/deferred/out-of-scope persistence
  capabilities; architecture recorded CERTIFIED · CHARACTERISED ·
  BOUNDED (D-7); E2-R1..E2-R4 confirmed compliant (D-8..D-11);
  IC-1..IC-4 unchanged (D-12); IC-5 compliance recorded successful
  (D-13); ECOS-F:2:5 (CA-1 Restart / Re-Read Validation) READY FOR
  COMMISSIONING (D-14 — readiness ≠ commission; separate commission
  required).

Dated update 2026-11-19 (ECOS-F:2:5 commission + execution): commission
  received and recorded verbatim (CA-1 Restart / Re-Read Validation —
  resolve CA-1 from Mechanism-Inferred to Demonstrated/Certified/Closed
  via the defined validation chain across P-1..P-3; A-1..A-10; D-1..D-7;
  AC1..AC26; T-1..T-6 mandatory). PostgreSQL server started per standing
  directive SD-1 (capability validation is a named required use).
  ECOS-F:2:5 EXECUTED — restart validation instrument delivered as new
  certification code only: internal/restart (two-phase persist/verify
  model with manifest handoff, per-provider RestartReports, cross-
  provider compare) + cmd/restartcheck CLI (one process per phase —
  Terminate Process honoured as execution fact, AC25); ZERO provider
  modifications (AC14, E2-R4). Certifying runs per provider as separate
  OS processes: positive re-read after restart exists · retrieved ·
  byte-identical · SHA-256-agreeing · contract-valid all true; negative
  re-attempts 10/10 ET-1 for generated index rule identities; absent
  probe ET-2 never success-shaped; duplicate probe ET-1 — PASS ×3;
  cross-provider restart equivalence 3/3 pairs AGREE (D-5).
  Verification: build/vet/test PASS (postgres live); regeneration gate
  PASS; cmd/certify PASS; zero contract artefact changes (E2-R3).
  Deliverables: docs/providers/restart-validation-specification.md (D-1)
  and docs/providers/ca-1-closure-recommendation.md (D-6 — closure
  requested at disposition). Results artefacts: ECOS-F-2-5-{filesystem,
  sqlite,postgres}-restart-report.yaml + ECOS-F-2-5-cross-provider-
  restart-equivalence.yaml + ECOS-F-2-5-certification-report.yaml.
  Execution record AC1..AC26 26/26 MET. Provider-owned postgres
  certification database disposed after report assembly; server stopped
  after evidence capture (SD-1 discipline). ECOS-F:2:5 NOT closed —
  awaits authority disposition; ECOS-F:2:6 (Inheritance Disposition &
  Records Closure-Readiness) NOT commissioned (E2-R2).

Dated update 2026-11-19 (ECOS-F:2:5 disposition): ECOS-F:2:5 ACCEPTED
  as COMPLETE and closed (D-1); CA-1 closure recommendation ACCEPTED —
  CA-1 recorded CLOSED (D-2 — no longer Mechanism-Inferred; now
  Demonstrated · Measured · Certified through execution evidence; final
  inherited capability inference from ECOS-F:1 removed); restart
  validation ACCEPTED across the certified provider set filesystem,
  sqlite, postgres (D-3); cross-provider restart equivalence CERTIFIED
  — verdict, ET classification and rule identity agreement preserved
  after process termination and restart (D-4); persistence architecture
  certified across admission, persistence, retrieval, validation,
  equivalence and restart boundaries — process lifecycle transitions no
  longer an unverified assumption (D-5); architecture recorded
  CERTIFIED · CHARACTERISED · BOUNDED · RESTART-VALIDATED (D-6);
  E2-R1..E2-R4 confirmed compliant (D-7..D-10); IC-1..IC-4 remain open
  and unchanged (D-11); IC-5 compliance recorded successful (D-12);
  ECOS-F:2:6 (Inheritance Disposition & Records Closure-Readiness)
  READY FOR COMMISSIONING (D-14 — readiness ≠ commission; separate
  commission required).

Dated update 2026-11-19 (ECOS-F:2:6 commission + execution): commission
  received and recorded verbatim (Inheritance Disposition & Records
  Closure-Readiness — governance and disposition activity only; A-1..
  A-10; D-1..D-8; AC1..AC25). ECOS-F:2:6 EXECUTED as a governance
  activity (no code touched): IC-1..IC-4 reviewed and explicitly routed
  onward per charter §9 (IC-1 DEFERRED → future contract-capable
  activity; IC-2 CARRIED → future authority review — no naming
  observations surfaced during ECOS-F:2, verified across 2:1..2:5
  execution records; IC-3 CARRIED → contract-capable activity; IC-4
  CARRIED → contract-amendment path only) — nothing silently lapses;
  IC-5 VERIFIED COMPLIANT across ECOS-F:2:1..2:5 (21 results artefacts;
  standing discipline continues); CA-1 confirmed CLOSED (2:5 D-2).
  Deliverables (tranche directory): D-1 inheritance disposition
  register, D-2 open items register, D-3 closure readiness assessment
  (charter SC-1..SC-9 9/9 SATISFIED — verdict CLOSURE-READY), D-4 record
  integrity assessment (7 commissions · 6 execution records · 5
  dispositions — 2:6 pending by design; 0 unrecorded, 0 undeclared
  declared-work items; session chronology intact; mirrors consistent),
  D-5 successor tranche preparation review (candidates A..D; no
  selection, no opening), D-6 closure recommendation (preconditions
  P-C1..P-C6), D-7 reconciliation package (0 unrecorded / 0 undeclared;
  re-runnable verification commands), D-8
  results/ECOS-F-2-6-record-integrity-inventory.yaml (governance
  manifest, inspection-verified — not presented as machine-measured).
  Verification: regeneration gate PASS (empty diff); build/vet PASS;
  cmd/certify CERTIFICATION PASS (register revision 1 unchanged; index
  11/11; drift PASS; fixtures 11/11). Zero contract changes (E2-R3);
  zero provider modifications (E2-R4); no successor tranche opened
  (AC24). Execution record AC1..AC25 25/25 MET. ECOS-F:2:6 NOT closed —
  awaits authority disposition. Next steps are authority acts, not
  work: 2:6 disposition → reconciliation review → milestone
  ECOS-F:2:M-01 acceptance → closure determination.

Dated update 2026-11-19 (ECOS-F:2:6 disposition): ECOS-F:2:6 ACCEPTED
  as COMPLETE and closed (D-1); inheritance disposition register
  ACCEPTED (D-2 — all inherited obligations possess
  Status/Destination/Rationale, nothing silently lapses);
  closure-readiness assessment ACCEPTED (D-3) — ECOS-F:2 READY FOR
  RECONCILIATION REVIEW; record-integrity assessment ACCEPTED (D-4);
  governance completeness recorded (D-5 — Implementation Coverage,
  Disposition Coverage, Inheritance Coverage and Record Coverage
  established for ECOS-F:2); scope boundary reminder (D-6 — IA-1..IA-10
  plus filesystem/sqlite/postgres implemented and certified; OP-1..OP-16
  remain recorded as absent or deferred and shall not be represented as
  implemented capability); reconciliation review may commence (D-7 —
  readiness determination, not commencement authority; the review has
  not been commissioned). Reconciliation Review Directive recorded:
  determine whether tranche objectives were achieved, inherited
  obligations correctly routed, closure justified and successor work
  required, while preserving the Implemented vs Deferred vs Absent
  capability distinction. With this determination the work-unit
  With this determination the work-unit
  sequence ECOS-F:2:1..2:6 is fully executed and dispositioned; the
  remaining steps are authority acts (reconciliation review → milestone
  ECOS-F:2:M-01 acceptance → closure determination).

Dated update 2026-11-19 (ECOS-F:2 Reconciliation Review — commission +
  execution): commission received and recorded verbatim (Commissioned
  Governance Review; RQ-1..RQ-5; RR-1..RR-6; outputs O-1..O-7;
  AC-1..AC-10). ECOS-F:2 RECONCILIATION EXECUTED as a governance review
  (no code touched, no providers modified, no contract changes, no
  successor opened). Machine-measured corroboration re-run at
  reconciliation time per RR-5: regeneration gate PASS (empty diff),
  Register revision 1 unchanged, linkage/index 11/11/taxonomy/path/
  drift PASS, fixtures 11/11 PASS, CERTIFICATION PASS; build/vet PASS;
  go test ./... exit 0 (9 packages ok, postgres suite skips per SD-1).
  Reconciliation report produced (ECOS-F-2-reconciliation-report.md,
  O-1..O-7): declared-work inventory reconciled 8 of 8 — 0 UNRECORDED,
  0 UNDECLARED; objective ACHIEVED (RQ-1); abstraction validated — three
  providers through one certification surface (RQ-2); inheritance
  handled CORRECTLY (RQ-3); closure readiness EVIDENCED — SC-1..SC-9 9/9
  SATISFIED (RQ-4); no successor work REQUIRED for closure — routed
  obligations and candidates A..D recorded for separate authority
  consideration (RQ-5); capability boundaries respected — IA-1..IA-10
  implemented from accepted evidence, OP-1..OP-16 bounded and
  non-implied, no synthetic completion found (RR-2..RR-4).
  Recommendations: ACCEPT milestone ECOS-F:2:M-01 (O-5); DETERMINE
  tranche closure once M-01 accepted (O-6 — precondition P-C3 the only
  one remaining). Confidence 40 (HIGH). Reconciliation records and
  recommends; it does not accept the milestone or close the tranche —
  both remain authority acts.

Dated update 2026-11-19 (ECOS-F:2:M-01 milestone acceptance + tranche
  closure determination — CLOSURE AUTHORITY): both acts received and
  recorded verbatim. ECOS-F:2:M-01 (Persistence Portability Milestone)
  ACCEPTED as **ACHIEVED** (D-1/D-2 — Persistence Portability ACHIEVED,
  Provider Validation ACHIEVED, Cross-Provider Equivalence CERTIFIED,
  Restart Behaviour CERTIFIED; F-8: no milestone element remains
  inferred). ECOS-F:2 determined **CLOSED — SUCCESSFUL** (closure D-1;
  D-3 Status CLOSED / Outcome SUCCESSFUL / M-01 ACHIEVED); D-2 directs
  lifecycle transition ACTIVE → PRIOR upon execution of closure
  lifecycle activities; D-4 records the persistence architecture as
  CERTIFIED · CHARACTERISED · BOUNDED · RESTART-VALIDATED for the
  implemented provider surface; D-5 capability boundary reminder —
  implemented capability is limited to IA-1..IA-10 and shall not be
  expanded by interpretation; outstanding capability remains OP-1..
  OP-16 with recorded status; D-6 directs a post-closure strategic
  assessment (topics A..D).

Dated update 2026-11-19 (lifecycle transition ACTIVE → PRIOR
  EXECUTED): transition executed per closure D-2 following the
  ECOS-F:1 TA-10 precedent. Post-closure strategic assessment produced
  per D-6 at `ECOS-F/ECOS-F-post-closure-strategic-assessment.md`
  (topics A persistence surface expansion OP-1..OP-7; B record model
  evolution OP-13/OP-14 via IC-4 contract-amendment path; C knowledge
  structure foundations OP-15/OP-16 deferred through IC-1; D
  knowledge-system architecture — Knowledge Platform vs Knowledge
  Corpus distinguished; recommendations only, opens nothing). Working
  state preserved verbatim at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/tranche-2/`
  (active-tranche.md, tranche-decor.md, tranche-open-report.md);
  ECOS-F:1's prior-tranche reference preserved losslessly at
  `ECOS-F/state/prior-tranche-ECOS-F-1-superseded.md`; prior-tranche.md
  replaced with the ECOS-F:2 closure reference; working-state artefacts
  retired from `.fugue/state/ecos/`; tranche-map updated. SD-1
  (PostgreSQL standing regression directive) carries forward. The
  ECOS-F programme enters inter-tranche state: **AWAITING AUTHORITY
  DIRECTION** — no active tranche; ECOS-F:3+ NOT OPENED; ECOS-G..I
  NOT OPENED.
```

Authority grants (verbatim sources in the session log §5):

```text
A1 pause lifts: none required — all inherited pauses carry forward
  unlifted; TA-R3 exclusion pauses retired (TA-10 D-4) and remain retired
  (TA-11 D-8); retirement ≠ authorisation
A2 opening authorisation: TA-11 D-1 — "The Authority hereby opens:
  ECOS-F:2" — Status: OPEN
A3 opening determinations: TA-11 D-2 (objective + success definition),
  D-3 (inheritance IC-1…IC-5 accepted), D-4 (CA-1 accepted), D-5 (scope),
  D-6 (canonical identifiers), D-7 (planning boundary), D-9 (delivery
  state: programme ACTIVE, active tranche ECOS-F:2)
```

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| P1 | ECOS-F:1 closed, full disposition coverage | MET | prior-tranche.md; TA-10 D-2/D-7; TA-09A D-4 |
| P2 | ECOS-F:1 reconciliation complete | MET | Tranche-A/reconciliation-report.md (+ TA-09A addendum; +10 MEDIUM) |
| P3 | Closure integrity | MET | TA-10 D-8 (milestone accepted; foundations established; inheritance defined; disposition coverage complete; no orphaned obligations) |
| P4 | Inheritance register accepted | MET | TA-11 D-3 |
| P5 | Capability items accepted | MET | TA-11 D-4 (CA-1) |
| P6 | Implementation foundation verifies | MET | Lattice corroborated 2026-11-19 (build/vet/test PASS; certification PASS 11/11; regeneration empty) |
| P7 | No active-tranche contradiction | MET | state domain held only programme-continuity files between TA-10 retirement and this opening |
| P8 | Methodology in force | MET | 2026-11-19 methodology clarification; TA-11 D-6 |
| P9 | Charter-of-record assembled + approved | MET (2026-11-19) | ECOS-F-2-charter.md produced under ECOS-F:2:0 commission; work units ECOS-F:2:1..2:6 + milestone ECOS-F:2:M-01 defined; implementation commissioning remains separate authority |

Result: **9/9 MET (P9 satisfied 2026-11-19 by ECOS-F:2:0 planning; originally 8/9 MET + P9 PENDING at opening, not silent).**

## Standing Pauses Carried Forward

Inherited (unlifted): ADR-RX-01 IN FORCE; post-closure cluster
execution/activation/unfencing authority ungranted; xm8 freeze discipline
(digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`);
HITL-3 five-fixture parse/IR regression sentinel; O-R10
consensus-before-arbitration; certified-surface authority requirement for
ECOS provider-path/transport work (does not bind independent Lattice record
work); deterministic-path byte-identity expectation; federated six-peer-root
shape (ECOS platform side); protected-area rules.

Retired (not carried): the ten ECOS-F:1 TA-R3 exclusion pauses — TRIGGER
COMPLETE, retired TA-10 D-4, remain retired TA-11 D-8; the seven excluded
capability domains remain out of scope via TA-11 D-5 as tranche scope, not
as pauses.

## Inheritance Register (accepted at opening — active obligations)

```text
IC-1  CCR-STAGE-1..42 — CC-2 residual staged register derivations
IC-2  CC-4 — naming / instrument-form review items
IC-3  CC-5 — C-R7 + OC-5 alignment items
IC-4  AQ-2 — envelope evolution (contract-amendment path only)
IC-5  Operational results-capture discipline
CA-1  Restart / Re-Read Validation (capability assessment item)
```

All OPEN, TRACKED, EXPLICIT — may not silently lapse (TA-11 D-3/D-4).
Routing detail: `Tranche-A/reconciliation-report.md` Routing Table.

## Work Unit Progress (dated 2026-11-19)

| Work unit | Status | Evidence |
|---|---|---|
| ECOS-F:2:1 — Provider Conformance Harness & Equivalence Specification | **CLOSED · ACCEPTED** (disposition 2026-11-19; D-1) | Commission record (verbatim), execution record (AC1..AC20 20/20 MET), disposition record (verbatim), results artefacts `results/ECOS-F-2-1-filesystem-baseline-conformance.yaml` + `results/ECOS-F-2-1-certification-report.yaml`, handoff `docs/providers/ECOS-F-2-2-HANDOFF.md`, equivalence spec `docs/providers/equivalence-specification.md` (lattice repo) |
| ECOS-F:2:2 — SQLite Persistence Provider | **CLOSED · ACCEPTED** (disposition 2026-11-19; D-1) | Commission record (verbatim, incl. Addendum A), execution record (AC1..AC28 28/28 MET; T-1..T-6 all implemented), disposition record (verbatim), results artefacts `results/ECOS-F-2-2-sqlite-conformance.yaml` + `results/ECOS-F-2-2-equivalence-report.yaml` (agree: true) + `results/ECOS-F-2-2-certification-report.yaml`, provider docs `docs/providers/sqlite.md`, handoff `docs/providers/ECOS-F-2-3-HANDOFF.md` (lattice repo) |
| ECOS-F:2:3 — PostgreSQL Persistence Provider | **CLOSED · ACCEPTED** (disposition 2026-11-19; D-1) | Commission record (verbatim, incl. Technical Environment Note), execution record (AC1..AC30 30/30 MET; T-1..T-6 all implemented; 17 tests live), disposition record (verbatim), results artefacts `results/ECOS-F-2-3-postgres-conformance.yaml` + `results/ECOS-F-2-3-cross-provider-equivalence-report.yaml` (both pairs agree: true) + `results/ECOS-F-2-3-certification-report.yaml`, provider docs `docs/providers/postgres.md`, handoff `docs/providers/ECOS-F-2-4-HANDOFF.md` (lattice repo) |
| ECOS-F:2:4 — Cross-Provider Certification & Equivalence Report | **CLOSED · ACCEPTED** (disposition 2026-11-19; D-1) | Commission record (verbatim), execution record (AC1..AC20 20/20 MET), disposition record (verbatim), machine-measured results artefacts `results/ECOS-F-2-4-{filesystem,sqlite,postgres}-conformance.yaml` + `results/ECOS-F-2-4-equivalence-filesystem-sqlite.yaml` + `results/ECOS-F-2-4-equivalence-cross-report.yaml` + `results/ECOS-F-2-4-certification-report.yaml`, derived D-1/D-2 consolidated reports, docs D-3/D-4/D-5 + `docs/providers/ECOS-F-2-5-HANDOFF.md` (lattice repo) |
| ECOS-F:2:5 — CA-1 Restart / Re-Read Validation | **CLOSED · ACCEPTED** (disposition 2026-11-19; D-1; CA-1 CLOSED D-2) | Commission record (verbatim), execution record (AC1..AC26 26/26 MET), disposition record (verbatim), machine-measured results artefacts `results/ECOS-F-2-5-{filesystem,sqlite,postgres}-restart-report.yaml` + `results/ECOS-F-2-5-cross-provider-restart-equivalence.yaml` (3/3 pairs AGREE) + `results/ECOS-F-2-5-certification-report.yaml`, instrument `internal/restart` + `cmd/restartcheck` (zero provider modifications), docs `docs/providers/restart-validation-specification.md` (D-1) + `docs/providers/ca-1-closure-recommendation.md` (D-6) (lattice repo) |
| ECOS-F:2:6 — Inheritance Disposition & Records Closure-Readiness | **CLOSED · ACCEPTED** (disposition 2026-11-19; D-1) | Commission record (verbatim), execution record, deliverables D-1 inheritance disposition register (IC-1..IC-4 routed onward per charter §9; IC-5 verified; CA-1 closed) + D-2 open items register + D-3 closure readiness assessment (SC-1..SC-9 9/9 SATISFIED — CLOSURE-READY) + D-4 record integrity assessment (7 commissions · 6 execution records · 5 dispositions; 0 unrecorded, 0 undeclared) + D-5 successor preparation review (no selection, no opening) + D-6 closure recommendation + D-7 reconciliation package (tranche dir) + D-8 `results/ECOS-F-2-6-record-integrity-inventory.yaml`; verification regeneration gate PASS (empty diff), build/vet PASS, `cmd/certify` CERTIFICATION PASS (register revision 1 unchanged; index 11/11; drift PASS; fixtures 11/11); zero contract changes (E2-R3), zero provider modifications (E2-R4), no successor tranche opened (AC24); disposition record (verbatim) — D-2 register ACCEPTED (nothing silently lapses), D-3 closure readiness ACCEPTED (ECOS-F:2 READY FOR RECONCILIATION REVIEW), D-4 record integrity ACCEPTED, D-5 governance completeness recorded, D-6 scope boundary reminder (IA-1..IA-10 implemented and certified; OP-1..OP-16 absent/deferred), D-7 reconciliation review may commence |

Tranche status: all six work units ECOS-F:2:1..2:6 **CLOSED · ACCEPTED** — work-unit sequence complete; **RECONCILIATION REVIEW EXECUTED 2026-11-19** (`ECOS-F-2-reconciliation-report.md`: 8/8 items RECORDED · 0 UNRECORDED · 0 UNDECLARED; objective achieved; inheritance correct; closure readiness evidenced; milestone M-01 acceptance and closure determination recommended — both remain authority acts). Programme remains OPEN · ACTIVE-TRANCHE — milestone acceptance and closure are authority acts, not commissioned work.

Rulings posture: E2-R1..E2-R4 **CONFIRMED** (ECOS-F:2:1 commission, 2026-11-19)
and **COMPLIANT** on ECOS-F:2:1 through ECOS-F:2:6 — disposition coverage
complete, every work unit's execution and disposition evidence recorded
(2026-11-19): E2-R1 equivalence
demonstrated filesystem ↔ sqlite (first portability proof, ECOS-F:2:2),
filesystem ↔ postgres plus sqlite ↔ postgres (second portability proof,
ECOS-F:2:3), and certified at tranche scope 3/3 pairs 0 divergences
(ECOS-F:2:4, byte-identity included) corpus-wide (agree: true all pairs)
and preserved after process restart (ECOS-F:2:5, 3/3 pairs AGREE);
E2-R2 serial discipline (2:1..2:6 executed in order and dispositioned;
no further work commissioned);
E2-R3 contract freeze (regeneration empty diff, re-verified at 2:6);
E2-R4 scope boundary (all three charter-named providers implemented and
certified — no provider stubs remain; no excluded domain scaffolded;
ECOS-F:2:4 modified no provider; ECOS-F:2:5 modified no provider —
instrument only, AC14; ECOS-F:2:6 modified no provider — governance only,
AC23).

Standing Directives (active):

```text
SD-1 (ECOS-F:2:3 disposition D-11, 2026-11-19) PostgreSQL standing
  regression and certification directive: whenever implementation,
  maintenance, enhancement, defect correction, certification activity or
  regression assessment requires PostgreSQL-backed verification, the
  PostgreSQL server shall be started and made available for test
  execution (provider enhancements/refactoring, regression testing,
  cross-provider certification, future certification activities, defect
  investigation, capability validation). Continuous running NOT
  required; the provider shall remain Testable, Reproducible,
  Re-Certifiable throughout its lifecycle. The server is execution
  infrastructure, not authoritative programme state (D-10).
```

## Authority Context (FM-M3 — informational)

Plain-language purpose: prove Lattice has a persistence architecture, not
merely a filesystem implementation — SQLite and PostgreSQL must consume the
same contracts, validators and fixtures without provider-specific
interpretation, with results captured as artefacts and restart/re-read
behaviour validated.

## Transition Confidence

```text
Score: 100 (HIGH) — updated 2026-11-19 after ECOS-F:2 reconciliation
Reconciliation consolidation: ECOS-F:2 reconciliation review EXECUTED —
8/8 declared items RECORDED, 0 UNRECORDED, 0 UNDECLARED; objective
achieved (RQ-1); abstraction validated across three providers through
one certification surface (RQ-2); inheritance correct, nothing lapses
(RQ-3); closure readiness evidenced 9/9 SC (RQ-4); machine-measured
corroboration fresh (regen/certify/test PASS); milestone M-01
acceptance + closure determination RECOMMENDED and remaining as
authority acts; score held at ceiling 100.
Disposition consolidation: ECOS-F:2:6 CLOSED · ACCEPTED (D-1) —
work-unit sequence fully dispositioned; ECOS-F:2 READY FOR
RECONCILIATION REVIEW (D-3/D-7); remaining steps are the reconciliation
review and closure authority; score held at ceiling 100.
Disposition consolidation: ECOS-F:2:5 CLOSED · ACCEPTED (D-1); CA-1
CLOSED (D-2) — final ECOS-F:1 capability inference removed; restart
validation + cross-provider restart equivalence CERTIFIED (D-3/D-4);
score held at ceiling 100.
ECOS-F:2:6 EXECUTED: inheritance fully dispositioned with explicit
destinations (IC-1..IC-4 routed onward; IC-5 verified; CA-1 closed);
record integrity verified (0 unrecorded, 0 undeclared); closure
readiness 9/9 SC satisfied — CLOSURE-READY; remaining steps are
authority acts (2:6 disposition → reconciliation → M-01 acceptance →
closure determination); score held at ceiling 100.
+5 ECOS-F:2:5 EXECUTED: CA-1 demonstrated by direct evidence, no longer
mechanism-inferred — full validation chain executed as separate OS
processes per provider (Terminate Process = execution fact); after-restart
positive re-read complete (byte-identity, SHA-256, contract validity);
negatives 10/10 ET-1 for generated index rules; probes classified exactly
(ET-2 absent / ET-1 duplicate); cross-provider restart equivalence 3/3
pairs AGREE; 26/26 AC MET — was 95 after ECOS-F:2:4 disposition
+5 ECOS-F:2:4 CLOSED · ACCEPTED: cross-provider equivalence CERTIFIED
(D-3 — no longer an assertion, certified evidence); persistence
architecture CERTIFIED · CHARACTERISED · BOUNDED (D-7); capability
inventory + outstanding register ACCEPTED as authoritative statements
(D-5/D-6) — was 90 after ECOS-F:2:4 execution (+5 cross-provider
equivalence certified at tranche scope 3/3 pairs 0 divergences,
architecture characterised and bounded, AC1..AC20 20/20 MET) — was 85
after ECOS-F:2:3 disposition (+5 second portability proof RECORDED;
all three providers CERTIFIED; D-11 standing directive) — was 80 after ECOS-F:2:3 execution (+5 second portability proof; +5
first work unit + first proof at ECOS-F:2:2) — was 70 after ECOS-F:2:0
planning (+15 closure evidence · +15 inheritance explicit · +10
methodology · +10 continuity · +10 scope coherence · +10 charter
assembled)
Decoupling: no unlifted pause blocks delivery; ECOS-F:2:1 through
ECOS-F:2:6 CLOSED · ACCEPTED and reconciliation review EXECUTED —
milestone ECOS-F:2:M-01 acceptance and closure determination are the
remaining authority acts, not commissioned work; no further delivery
work is commissioned (E2-R2).
```
