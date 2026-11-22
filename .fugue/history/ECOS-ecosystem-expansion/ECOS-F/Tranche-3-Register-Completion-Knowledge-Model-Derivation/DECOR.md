# Tranche DECOR — ECOS-F:3

Status: ACTIVE
DECOR anchor: DECOR-ECOS.9 (ECOS-F:3 Activation) — activated 2026-11-19
under the ECOS-F:3 Tranche Opening Determination (verbatim record at
`ECOS-F-3-tranche-opening-determination.md`; charter-of-record at
`ECOS-F-3-charter.md`, TIER-3 provenance)
Structure: five sections per fugue-governance/decor-model.md §3

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| — | None recorded at activation | No ruling set was granted with the ECOS-F:3 opening determination or charter; no R-IDs invented. Rulings enter only via separate recorded authority acts |

## Design

Mandate (Opening Determination, verbatim basis): convert the staged
register surface CCR-STAGE-1..42 from class-level placeholders into
field-level derivations suitable for future implementation and
certification. Strategic objective: transform Knowledge-Class
Definitions into Field-Level Knowledge Models for the ECOS
knowledge-layer architecture.

Primary outcomes (Opening Determination): O-1 discharge IC-1 through
explicit derivation activity; O-2 create complete field-level
specifications for the knowledge-layer class families; O-3 prepare the
knowledge-layer record model for future persistence implementation;
O-4 reduce architectural uncertainty ahead of capability expansion work.

Success criteria (Opening Determination): SC-1 IC-1 is discharged;
SC-2 every staged register class possesses a field-level derivation;
SC-3 no knowledge-layer class remains a placeholder; SC-4 dependency
chains for future capability work are explicit; SC-5 future collection
and relationship work can proceed from completed specifications rather
than staged concepts.

Classification (Charter): Contract-Capable · Model-Defining ·
Non-Implementation.

Exit expectation (Charter Exit Condition, verbatim basis): the tranche
exits when IC-1 Closed, CCR-STAGE-1..42 Derived, Knowledge Model
Complete — and successor capability work can proceed from a completed
register rather than staged architectural intent.

Programme outcomes supported: the ECOS-F knowledge-layer chain recorded
in the ECOS-F Post-Closure Strategic Assessment — field-level register
completion (IC-1) is the dependency root for every later capability
stratum (capability extension, envelope/lifecycle, collections/
relationships, discovery/understanding). Successor capability work
proceeds from completed specifications, not staged concepts.

Initial work programme (defined by the Opening Determination, NOT yet
commissioned): ECOS-F:3:1 — Register Audit & Derivation Baseline
(establish the authoritative inventory of remaining staged classes and
the derivation sequence required to complete them). Commissioning
requires a separate authority act.

### Non-Goals

- No implementation of Update, Delete, Query, Indexing, Pagination,
  Transactions or Concurrency (Opening Determination §Excluded)
- No implementation of Collection Persistence, Relationship
  Persistence, Discovery, Understanding, Governance Runtime, Mesh or
  Federation (Opening Determination §Excluded)
- No delivery of Collections, Relationships, Discovery, Understanding
  or Corpus Construction — only the model foundations (Charter §Explicit
  Non-Goals)
- Knowledge Corpus construction remains outside ECOS-F scope and
  requires separate programme authority (Opening Determination §Boundary
  Statement)

## Extensions

Work streams authorised for this tranche (source: Authorised — granted
by the Opening Determination §Scope):

| Stream | Content | Source |
|---|---|---|
| Register Derivation | CCR-STAGE-1..42 field-level completion | Authorised (Opening Determination §Included) |
| Knowledge-Layer Families | staged families within FA, FB, FC, FD, FE, FF as recorded by the strategic assessment | Authorised (Opening Determination §Included) |
| Contract Derivation | identity, fields, relationships, constraints, lifecycle expectations for staged classes | Authorised (Opening Determination §Included) |
| Dependency Mapping | explicit dependencies between Collections / Relationships / Discovery / Understanding and the underlying register | Authorised (Opening Determination §Included) |

### Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| ECOS-F:2:6 open items register / prior-tranche.md (ECOS-F:2) §Deferred Items | IC-1 CCR-STAGE-1..42 field-level derivations | This tranche — the mandate itself (Opening Determination Outcomes/SC-1..SC-3) | Adopted — discharge target |
| prior-tranche.md (ECOS-F:2) §Deferred Items; ECOS-F:2:6 D-2 | IC-2 CC-4 naming / instrument-form flags | This tranche for review and routing | Adopted for review and routing (no naming observations surfaced during ECOS-F:2; review during derivation) |
| prior-tranche.md (ECOS-F:2) §Deferred Items; ECOS-F:2:6 D-2 | IC-3 CC-5 alignment items C-R7 + OC-5 | This tranche for review and routing | Adopted for review and routing |
| prior-tranche.md (ECOS-F:2) §Deferred Items; ECOS-F:2:6 D-2 | IC-4 AQ-2 envelope evolution | This tranche for review and routing (contract-amendment path only; envelope amendment is not this tranche's mandate) | Adopted for review and routing |
| prior-tranche.md (ECOS-F:2) §Deferred Items; ECOS-F:2:6 D-4 (IC-5 BINDING) | IC-5 Results Capture Discipline | This tranche — standing discipline | Adopted — BINDING for all ECOS-F:3 work units |
| ECOS-F:2:5 D-2 (CA-1 CLOSED) | CA-1 Restart / Re-Read Validation | Closed — Demonstrated · Measured · Certified | Not inherited (consumed by ECOS-F:2:5) |

### Inherited Programme Obligations

- IC-1..IC-5 accepted for review and routing (Opening Determination
  §Inherited Obligations, verbatim); dispositions as per the Routed
  DECOR Items table above
- ECOS-F inheritance chain traceable: ECOS-F:1 TA-09 D-2 → ECOS-F:2
  charter §9 → ECOS-F:2:6 inheritance disposition register → this
  tranche

## Constraints

- All inherited programme pauses carried forward unlifted (session-log
  §5 A1): ADR-RX-01; post-closure cluster authority ungranted; xm8
  freeze discipline (digest
  `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`);
  HITL-3 parse/IR regression sentinel; O-R10 consensus-before-
  arbitration; certified-surface authority requirement (does not bind
  independent Lattice record work); deterministic-path byte-identity
  expectation; federated six-peer-root shape (ECOS platform side);
  protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`
  approval-gated)
- SD-1 PostgreSQL standing regression directive carried forward
  (prior-tranche.md §Standing Pauses; source ECOS-F:2:3 D-11) — applies
  whenever PostgreSQL-backed evidence is required
- E2-R3 (Contract Freeze) was ECOS-F:2-tranche-scoped and expired at
  closure; register modification is authorised ECOS-F:3 activity but
  must proceed through recorded work units with regeneration and
  certification evidence (IC-5), never silently
- Classification boundary (Charter): Non-Implementation — derivation
  and specification only; no capability implementation
- Boundary statement (Opening Determination): Knowledge Platform work
  only; no Knowledge Corpus construction (separate programme authority)
- Serial commissioning discipline: ECOS-F:3:1 is defined but NOT
  commissioned; execution requires separate authority per work unit
- No modification of any other tranche's records; promoted opening
  records become protected on ratification

## Opportunities

- IC-4 AQ-2 envelope-evolution review during derivation: field-level
  derivations may record envelope-compatibility observations for the
  future contract-amendment cycle (source: strategic assessment Topic
  B pairing) — non-mandatory; records observations, performs no
  amendment
- Candidate pairings for successor capability work: register completion
  prepares candidates A (Register Expansion — discharged here) and the
  register side of C (Persistence Capability Extension) and D
  (Discovery / Relationships / Collections) from the ECOS-F:2:6
  successor preparation review (source: strategic assessment §Sequencing
  Recommendations) — non-mandatory; succession remains authority-directed
- Derivation sequence optimisation: ECOS-F:3:1's audit may identify
  batching efficiencies across family groups (FA/FB/FC/FD/FE/FF)
  (source: Opening Determination §Initial Work Programme) — non-mandatory

## Risks

- Derivation-quality risk: field-level derivations must be
  contract-capable (Classifications: Contract-Capable) — weak
  derivations recreate the placeholder problem at field level
  (mitigation: derivation review against the certification framework;
  IC-5 evidence per work unit)
- Scale risk: 42 staged classes across six families is the largest
  single register-derivation surface attempted in ECOS-F (mitigation:
  ECOS-F:3:1 establishes the authoritative inventory and derivation
  sequence before derivation begins)
- Regeneration coupling risk: register changes regenerate generated
  types/validators/fixtures — derivation activity must account for
  regeneration and certification evidence in its verification posture
  (mitigation: work-unit-level regeneration gates, as practised in
  ECOS-F:2)
- Cross-family dependency risk: collection/relationship/discovery/
  understanding classes may require cross-family constraint derivation
  that surfaces sequencing dependencies (mitigation: Dependency Mapping
  is an authorised in-scope stream; dependencies recorded explicitly —
  SC-4)
- Inheritance-routing risk: IC-2/IC-3 review items (naming, C-R7/OC-5
  alignment) may surface during derivation and require routing decisions
  (mitigation: items are adopted for review and routing in this tranche;
  decisions recorded, nothing silently lapses)

---

## DECOR Reconciliation — 2026-11-19 (at the ECOS-F:3:1 acceptance write point)

Reconciliation performed per fugue-governance/decor-model.md §8 at the
write point of the ECOS-F:3:1 Acceptance Determination (`ECOS-F-3-1-
acceptance-determination.md`, recorded verbatim). Every active DECOR
element was evaluated; no element ignored; each item receives one
§8 disposition with cited evidence. This is a mid-tranche reconciliation:
the DECOR anchor **remains ACTIVE** — the lifecycle state `Reconciled`
(decor-model §4/§5) is the pre-ratification closure state and is not
entered while the tranche scope remains open and derivation evidence is
still accruing. New evidence from subsequent work units updates these
dispositions through recorded reconciliation; no element is closed
silently.

### Rulings

| Element | Disposition | Evidence |
|---|---|---|
| Rulings set (none recorded at activation) | RECORDED — confirmed; no ruling has been introduced since activation; no R-IDs invented | DECOR.md §Rulings; `ECOS-F-3-tranche-opening-determination.md` (no ruling set granted); `session-log.md` (no ruling act recorded) |

### Design

| Element | Disposition | Evidence |
|---|---|---|
| Mandate (CCR-STAGE-1..42 → field-level derivations; discharge IC-1) | RECORDED — unchanged and accurate; ECOS-F:3:1 executed entirely within it | `ECOS-F-3-1-acceptance-determination.md` D-5 (no unauthorised derivation/contract amendment/implementation) |
| O-1 discharge IC-1 | PARTIAL — IC-1 transformed from Inherited Obligation into Measured Derivation Programme; NOT discharged | `ECOS-F-3-1-acceptance-determination.md` D-4 |
| O-2 complete field-level specifications | DEFERRED — no field-level derivation produced; derivation activity not yet commissioned | `ECOS-F-3-1-acceptance-determination.md` F-10; D-7 |
| O-3 record model prepared for future persistence implementation | DEFERRED — contingent on O-2 derivation activity | `ECOS-F-3-1-acceptance-determination.md` F-10 |
| O-4 architectural uncertainty reduced | PARTIAL — uncertainty around the staged register surface eliminated (inventory, readiness, dependencies, critical path all established facts); full outcome pending derivations | `ECOS-F-3-1-acceptance-determination.md` D-2, F-13 |
| SC-1 IC-1 discharged | RECORDED — open, not yet satisfied; measured posture recorded | `ECOS-F-3-1-acceptance-determination.md` D-4 |
| SC-2 every staged class derived | RECORDED — open; baseline: 34 Ready, 7 Requires Clarification, 1 no-derivation-owed determination required | `ECOS-F-3-1-ccr-stage-inventory.md`; `ECOS-F-3-1-derivation-readiness-assessment.md`; acceptance F-3 |
| SC-3 no class remains a placeholder | RECORDED — open; audit verified current placeholder state 42 staged 1:1 | `ECOS-F-3-1-register-audit-report.md` F-1; acceptance F-1 |
| SC-4 dependency chains explicit | RECORDED — substantively supported: 12 evidence-cited dependencies mapped, no cycles; accepted as tranche planning baseline | `ECOS-F-3-1-dependency-map.md` §2 (D1–D12) §4; acceptance D-3 |
| SC-5 successor work proceeds from completed specifications | RECORDED — open; contingent on SC-2/SC-3 by design | `ECOS-F-3-tranche-opening-determination.md` §Success Criteria; `ECOS-F-3-charter.md` §Success Definition |
| Classification Contract-Capable · Model-Defining · Non-Implementation | RECORDED — confirmed; respected by ECOS-F:3:1 (audit/baseline only) | `ECOS-F-3-1-acceptance-determination.md` D-5, F-10 |
| Exit condition (IC-1 Closed; CCR-STAGE-1..42 Derived; Knowledge Model Complete) | RECORDED — open; not yet approached | `ECOS-F-3-1-acceptance-determination.md` D-4, D-7 |
| Non-Goals (§Non-Goals, 4 items) | RECORDED — confirmed; none breached by ECOS-F:3:1 | `ECOS-F-3-1-acceptance-determination.md` D-5, F-10 |
| Initial work programme | RECORDED — updated by fact: ECOS-F:3:1 executed and ACCEPTED as COMPLETE and closed; ECOS-F:3:2 recognised as next logical cohort, NOT commissioned | `ECOS-F-3-1-acceptance-determination.md` D-1, D-8 |

### Extensions (authorised streams)

| Stream | Disposition | Evidence |
|---|---|---|
| Register Derivation | PARTIAL — baselined (complete inventory, readiness classifications, derivation sequence, proposed cohort catalogue); no field-level derivations produced | `ECOS-F-3-1-ccr-stage-inventory.md`; `ECOS-F-3-1-derivation-sequencing-report.md`; acceptance D-2, F-10 |
| Knowledge-Layer Families | PARTIAL — 43 classes across 7 family files enumerated (F-A 8, F-B 7, F-C 9, F-D 6, F-E 3, F-F 7, FABRIC 3); derivation not begun | `ECOS-F-3-1-register-audit-report.md` F-1; acceptance F-1 |
| Contract Derivation | PARTIAL — identity/fields/relationships/constraints/lifecycle expectations defined at baseline level (readiness + sequence + dependency positions); no derivations produced | `ECOS-F-3-1-derivation-readiness-assessment.md`; `ECOS-F-3-1-dependency-map.md` §3; acceptance F-10 |
| Dependency Mapping | RECORDED — delivered and accepted: D1–D12 evidence-cited, no cycles, accepted as tranche planning baseline (future commissions may amend batching, shall not silently disregard dependencies) | `ECOS-F-3-1-dependency-map.md` §2, §4; acceptance D-3 |

### Routed DECOR Items (inherited obligations)

| Item | Disposition | Evidence |
|---|---|---|
| IC-1 CCR-STAGE-1..42 | PARTIAL — BASELINED, not discharged: complete disposition coverage for all 42 staged refs (34 derivations + 7 clarifications→derivations + 1 explicit no-derivation determination) | `ECOS-F-3-1-acceptance-determination.md` D-4; `ECOS-F-3-1-derivation-sequencing-report.md` |
| IC-2 CC-4 naming flags | DEFERRED — review pending during derivation; OBS-2 (FF-/FABRIC prefix label collision) recorded as first IC-2-relevant input; no routing decision owed yet | `ECOS-F-3-1-register-audit-report.md` F-9 (OBS-2); acceptance D-8 context |
| IC-3 CC-5 (C-R7, OC-5) | DEFERRED — OBS-4: not yet triggerable; no naming or C-R7/OC-5 alignment observations surfaced at audit; pending derivation activity | `ECOS-F-3-1-register-audit-report.md` F-9 (OBS-4) |
| IC-4 AQ-2 envelope evolution | DEFERRED — pending; no envelope-compatibility observations surfaced at audit; review opportunity remains available during derivation | `ECOS-F-3-1-register-audit-report.md` F-9 (no envelope observations recorded) |
| IC-5 Results Capture Discipline | RECORDED — verified COMPLIANT for ECOS-F:3:1 (three IC-5 results artefacts recorded); remains BINDING for all future ECOS-F:3 work units | `results/ECOS-F-3-1-register-inventory.yaml`, `results/ECOS-F-3-1-verification.yaml`, `results/ECOS-F-3-1-audit-manifest.yaml`; acceptance D-6 |
| CA-1 Restart / Re-Read Validation | RECORDED — unchanged: CLOSED by ECOS-F:2:5, not inherited | DECOR.md §Routed DECOR Items (CA-1 row); `ECOS-F-3-1-acceptance-determination.md` (no CA-1 reopening) |

### Constraints

| Constraint | Status | Evidence |
|---|---|---|
| Inherited programme pauses carried unlifted | CONFIRMED — all carried forward unlifted; none lifted | `.fugue/state/ecos/active-tranche.md` §Standing Pauses Carried Forward; `session-log.md` §5 A1 |
| SD-1 PostgreSQL standing regression directive | CONFIRMED — carried; not triggered by ECOS-F:3:1 (read-only audit, no PostgreSQL-backed evidence required) | `.fugue/state/ecos/active-tranche.md` §Standing Pauses; `results/ECOS-F-3-1-verification.yaml` |
| E2-R3 expiry note (register modification via recorded work units only) | CONFIRMED — accurate; no register modification occurred at ECOS-F:3:1 | `ECOS-F-3-1-acceptance-determination.md` D-5, F-10 |
| Non-Implementation classification boundary | CONFIRMED — respected | `ECOS-F-3-1-acceptance-determination.md` D-5, F-10 |
| Knowledge Platform boundary (no Corpus construction) | CONFIRMED — respected | `ECOS-F-3-1-register-audit-report.md` (audit scope only); acceptance D-5 |
| Serial commissioning discipline | CONFIRMED — ECOS-F:3:1 commissioned and closed; ECOS-F:3:2 RECOGNISED not commissioned | `ECOS-F-3-1-acceptance-determination.md` D-7, D-8 |
| No modification of other tranches' records | CONFIRMED — this reconciliation and ECOS-F:3:1 records touch only Tranche-3 records, `.fugue/state/ecos/` and the registry | `ECOS-F-3-1-acceptance-determination.md` D-5; INDEX refresh 30/31/32 |

### Opportunities

| Opportunity | Status | Evidence |
|---|---|---|
| IC-4 envelope-evolution observations during derivation | DEFERRED (carried) — remains available; no observations surfaced at audit | `ECOS-F-3-1-register-audit-report.md` F-9 |
| Candidate pairings for successor capability work | RECORDED (carried) — unchanged; ECOS-F:3:2..3:7 recorded as PROPOSED ONLY; succession remains authority-directed | `ECOS-F-3-1-proposed-work-unit-catalogue.md`; acceptance D-8 |
| Derivation sequence optimisation | RECORDED — realised: 8-cohort derivation order collapsed into proposed six-unit catalogue ECOS-F:3:2..3:7 covering 42/42 staging refs | `ECOS-F-3-1-derivation-sequencing-report.md`; `ECOS-F-3-1-proposed-work-unit-catalogue.md`; acceptance F-9 |

### Risks

| Risk | Status | Evidence |
|---|---|---|
| Derivation-quality (weak derivations recreate placeholders at field level) | ACCEPTED — carried forward, live; mitigation strengthened by baseline readiness classifications and per-class rationale | `ECOS-F-3-1-derivation-readiness-assessment.md`; acceptance D-2 |
| Scale (42 classes × 6 families) | ACCEPTED — carried forward; mitigation partially executed (authoritative inventory + derivation sequence accepted); residual execution-scale risk remains until derivations complete | `ECOS-F-3-1-acceptance-determination.md` D-2, D-3 |
| Regeneration coupling | ACCEPTED — carried forward; no register mutation occurred at ECOS-F:3:1 (regen gate PASS empty diff demonstrates the verification posture, not derivation-time behaviour) | `results/ECOS-F-3-1-verification.yaml`; acceptance F-11 |
| Cross-family dependency | ACCEPTED — partially mitigated: D1–D12 mapped, no cycles; new dependencies may crystallise at derivation and must be recorded per family work unit (OBS-3 derivation-time recording) | `ECOS-F-3-1-dependency-map.md` §2, §4; `ECOS-F-3-1-register-audit-report.md` F-9 (OBS-3) |
| Inheritance-routing (IC-2/IC-3 surfacing during derivation) | ACCEPTED — carried forward; OBS-2 confirms items can surface (prefix collision → IC-2 input); routing paths recorded, nothing lapses | `ECOS-F-3-1-register-audit-report.md` F-9 (OBS-2, OBS-4) |

### Contradiction Sweep

Cross-checked: `ECOS-F-3-charter.md` ↔ `ECOS-F-3-tranche-opening-determination.md` ↔ DECOR.md §§1–5 ↔ ECOS-F:3:1 commission/execution/acceptance records ↔ `.fugue/state/ecos/active-tranche.md` ↔ `.fugue/state/ecos/tranche-map.md` ↔ INDEX refreshes 30/31. **No contradictions found.** Acceptance D-3 explicitly protects the dependency baseline against silent batching-driven disregard; D-4 keeps IC-1 open; D-7/D-8 preserve serial commissioning. Confidence posture unchanged: ECOS-F:3 remains 50 MEDIUM pending recorded derivation evidence.

### Reconciliation Summary

```text
Reconciliation performed    2026-11-19 (ECOS-F:3:1 acceptance write point)
Elements evaluated          Rulings 1 · Design 14 · Extensions 4 ·
                            Routed Items 6 · Constraints 7 ·
                            Opportunities 3 · Risks 5 (40 rows)
Dispositions (§8)           RECORDED 16 · PARTIAL 6 · DEFERRED 6 ·
                            REJECTED 0 · SUPERSEDED 0
Statuses (§9)               Constraints CONFIRMED 7 (all carried);
                            Risks ACCEPTED-carried 5
Unresolved / silent lapses  NONE
Contradictions              NONE
DECOR anchor                ACTIVE (mid-tranche; Reconciled state not
                            entered — scope open, evidence accruing)
IC-1                        BASELINED, NOT discharged
ECOS-F:3:2                  RECOGNISED, NOT commissioned
```

---

## DECOR Reconciliation — 2026-11-19 (refresh 33, at the ECOS-F:3:2 execution write point)

Reconciliation performed per fugue-governance/decor-model.md §8 at the
write point of ECOS-F:3:2 execution (`ECOS-F-3-2-execution-record.md`;
derivation evidence D-1..D-7; user-directed reconciliation alongside
execution). Every active DECOR element re-evaluated; no element ignored;
each item receives one §8 disposition with cited evidence. Mid-tranche
reconciliation: the DECOR anchor **remains ACTIVE** — `Reconciled`
(decor-model §4/§5) is not entered while 35 staged classes remain and the
ECOS-F:3:2 disposition determination is outstanding. New evidence from
subsequent work units updates these dispositions through recorded
reconciliation; no element is closed silently.

### Rulings

| Element | Disposition | Evidence |
|---|---|---|
| Rulings set (none recorded at activation) | RECORDED — confirmed; no ruling has been introduced since activation; no R-IDs invented | DECOR.md §Rulings; `ECOS-F-3-tranche-opening-determination.md` (no ruling set granted); `session-log.md` (no ruling act recorded through ECOS-F:3:2 execution) |

### Design

| Element | Disposition | Evidence |
|---|---|---|
| Mandate (CCR-STAGE-1..42 → field-level derivations; discharge IC-1) | RECORDED — unchanged and accurate; ECOS-F:3:2 executed entirely within it (F-A cohort only; no out-of-scope derivation) | `ECOS-F-3-2-execution-record.md` Governance Declarations; `ECOS-F-3-2-register-amendment-record.md` §Non-Amendments |
| O-1 discharge IC-1 | PARTIAL — advanced from BASELINED: 8/43 classes field-level derived or better; staged 42→35; NOT discharged | `ECOS-F-3-2-execution-record.md` §IC-1 Position; `results/ECOS-F-3-2-derivation-manifest.yaml` ic1_position |
| O-2 complete field-level specifications | PARTIAL — first family complete: 7 classes, 93 fields, 32 invariants derived with per-field owning-record citations; F-B..FF families outstanding | `ECOS-F-3-2-fa-relationship-derivation-report.md`; `ECOS-F-3-2-fa-understanding-derivation-report.md`; `ECOS-F-3-2-fa-collection-derivation-report.md`; `results/ECOS-F-3-2-derivation-manifest.yaml` totals |
| O-3 record model prepared for future persistence implementation | PARTIAL — F-A knowledge-model contracts now exist at field level (status `field-level-derived`, generation deferred); persistence implementation remains future commissioned work | `ECOS-F-3-2-register-amendment-record.md` A-2 (status vocabulary; generation deferred) |
| O-4 architectural uncertainty reduced | PARTIAL — F-A cohort uncertainty eliminated (derived, verified, certified); root dependency chain (CCR-STAGE-1, CCR-STAGE-6) discharged | `ECOS-F-3-2-execution-record.md` SC table; `ECOS-F-3-2-certification-report.md` |
| SC-1 IC-1 discharged | RECORDED — open; advanced to partial discharge (35 staged remain) | `ECOS-F-3-2-execution-record.md` §IC-1 Position |
| SC-2 every staged class derived | PARTIAL — 7/42 staged classes derived; 35 remain across F-B..FF | `results/ECOS-F-3-2-derivation-manifest.yaml` totals; `docs/contracts/generated/crosswalk.md` (staged total 35) |
| SC-3 no class remains a placeholder | PARTIAL — F-A family fully placeholder-free (1 implemented + 7 derived); 35 staged placeholders remain | `lattice/contracts/families/fa-knowledge.yaml` (zero `field_derivation: staged` entries); crosswalk staged register |
| SC-4 dependency chains explicit | RECORDED — strengthened: five newly-surfaced reference-typed dependency edges recorded with evidence (Relationship→FA-PERSPECTIVE; Engram→FA-PERSPECTIVE/FA-UNDERSTANDING-EVENT; Event→FA-PERSPECTIVE/FA-ENGRAM), no cycles; 3:1 baseline map NOT amended per discipline | `ECOS-F-3-2-fa-relationship-derivation-report.md` §Newly-Surfaced Reference Dependency; `ECOS-F-3-2-fa-understanding-derivation-report.md` §Newly-Surfaced Reference Dependencies; `results/ECOS-F-3-2-derivation-manifest.yaml` newly_surfaced_reference_dependencies |
| SC-5 successor work proceeds from completed specifications | PARTIAL — F-A semantics (relationships, engrams, events, perspectives, lenses, collections) now exist as completed specifications for later capability work; contingent on remaining cohorts | `ECOS-F-3-2-execution-record.md` SC-5 |
| Classification Contract-Capable · Model-Defining · Non-Implementation | RECORDED — confirmed; respected by ECOS-F:3:2 (derivation only; no capability implementation; generator/test amendments are recorded register-maintenance consequences, not implementation) | `ECOS-F-3-2-register-amendment-record.md` A-3, A-4 governance character; `ECOS-F-3-2-execution-record.md` AC29 |
| Exit condition (IC-1 Closed; CCR-STAGE-1..42 Derived; Knowledge Model Complete) | RECORDED — open; not yet approached (35 staged remain) | `ECOS-F-3-2-execution-record.md` §IC-1 Position |
| Non-Goals (§Non-Goals, 4 items) | RECORDED — confirmed; none breached by ECOS-F:3:2 (no Update/Delete/Query/etc.; no Collections/Relationships/Discovery/Understanding implementation; no Corpus construction) | `ECOS-F-3-2-execution-record.md` Governance Declarations |
| Initial work programme | RECORDED — updated by fact: ECOS-F:3:2 commissioned (this turn) and EXECUTED; submitted for disposition — no self-acceptance; cohort 1 of the proposed catalogue | `ECOS-F-3-2-fa-knowledge-cohort-derivation-commission.md`; `ECOS-F-3-2-execution-record.md` §Submission; `ECOS-F-3-1-proposed-work-unit-catalogue.md` (cohort 1 = F-A) |

### Extensions (authorised streams)

| Stream | Disposition | Evidence |
|---|---|---|
| Register Derivation | PARTIAL — advanced: 7 staged entries promoted to `field-level-derived` (CCR-STAGE-1..7); staged count 42→35; derivation order followed as mandated | `ECOS-F-3-2-register-amendment-record.md` A-2; `docs/contracts/generated/crosswalk.md` (derived 7 / staged 35) |
| Knowledge-Layer Families | PARTIAL — F-A family complete (first of seven families); F-B..F-F and FABRIC families untouched | `lattice/contracts/families/fa-knowledge.yaml`; `ECOS-F-3-2-register-amendment-record.md` §Non-Amendments |
| Contract Derivation | PARTIAL — identity/fields/relationships/constraints/lifecycle now derived for the F-A cohort (93 fields, 32 invariants, 12 enumerated sets with recorded authority); remaining families at baseline level | `results/ECOS-F-3-2-derivation-manifest.yaml` (enumerated_sets, recorded_not_enumerated); D-1/D-2/D-3 reports |
| Dependency Mapping | RECORDED — baseline intact (D1–D12 unamended); five reference-typed edges surfaced at derivation and recorded in work-unit evidence (no cycles; not ordering edges) | `ECOS-F-3-1-dependency-map.md` (unchanged); `results/ECOS-F-3-2-derivation-manifest.yaml` newly_surfaced_reference_dependencies |

### Routed DECOR Items (inherited obligations)

| Item | Disposition | Evidence |
|---|---|---|
| IC-1 CCR-STAGE-1..42 | PARTIAL — advanced from BASELINED to partial discharge: CCR-STAGE-1..7 derived (8/43 classes derived-or-better incl. FA-ASSERTION); 35 staged remain; disposition coverage intact (every staged ref still has status, destination, path) | `ECOS-F-3-2-execution-record.md` §IC-1 Position; `results/ECOS-F-3-2-derivation-manifest.yaml` ic1_position |
| IC-2 CC-4 naming flags | DEFERRED — carried; F-A cohort derivation surfaced no naming observations (CC-4 discipline notes were maintained per entry: deferral never silently lapsed); OBS-2 (FF-/FABRIC prefix collision) remains the recorded input, review pending | `ECOS-F-3-2-register-amendment-record.md` A-2 (deferral_note semantics); `ECOS-F-3-1-register-audit-report.md` F-9 (OBS-2) |
| IC-3 CC-5 (C-R7, OC-5) | DEFERRED — carried; no C-R7/OC-5 alignment observations surfaced during F-A derivation; remains pending derivation activity in later cohorts | `ECOS-F-3-2-execution-record.md` Governance Declarations; `ECOS-F-3-1-register-audit-report.md` F-9 (OBS-4) |
| IC-4 AQ-2 envelope evolution | DEFERRED → OBSERVATION RECORDED — the ECOS-F:3:2 register revision bump (1→2 with `supported_revisions: [1, 2]`, persisted rev-1 records remain conformant) is an envelope-compatibility observation recorded for the future IC-4 review; performed as sanctioned derivation mechanics, no envelope structure amended | `ECOS-F-3-2-register-amendment-record.md` A-1; `ECOS-F-3-2-certification-report.md` §Revision-2 Interchange Note |
| IC-5 Results Capture Discipline | RECORDED — verified COMPLIANT for ECOS-F:3:2 (two dedicated results artefacts recorded; all deliverable claims cite path + locator); remains BINDING | `results/ECOS-F-3-2-derivation-manifest.yaml`; `results/ECOS-F-3-2-verification.yaml`; `ECOS-F-3-2-execution-record.md` AC27 |
| CA-1 Restart / Re-Read Validation | RECORDED — unchanged: CLOSED by ECOS-F:2:5, not inherited; revision-bump compatibility explicitly preserves the certified restart posture (rev-1 fixtures still valid; E-VERSION discipline intact) | DECOR.md §Routed DECOR Items (CA-1 row); `ECOS-F-3-2-certification-report.md` §Revision-2 Interchange Note |

### Constraints

| Constraint | Status | Evidence |
|---|---|---|
| Inherited programme pauses carried unlifted | CONFIRMED — all carried forward unlifted; none lifted by ECOS-F:3:2 | `.fugue/state/ecos/active-tranche.md` §Standing Pauses Carried Forward; `ECOS-F-3-2-execution-record.md` Governance Declarations |
| SD-1 PostgreSQL standing regression directive | CONFIRMED — carried; not engaged (ECOS-F:3:2 required no PostgreSQL-backed evidence; standard test-suite execution is not evidence production) | `results/ECOS-F-3-2-verification.yaml` (verification scope); `ECOS-F-3-2-certification-report.md` (FA-ASSERTION-based certification) |
| E2-R3 expiry note (register modification via recorded work units only) | CONFIRMED — exercised correctly: register modification occurred inside a recorded commissioned work unit with regeneration + certification evidence (IC-5), never silently | `ECOS-F-3-2-register-amendment-record.md` (all four amendments recorded); `ECOS-F-3-2-regeneration-report.md`; `ECOS-F-3-2-certification-report.md` |
| Non-Implementation classification boundary | CONFIRMED — respected; no capability implemented; generator truthfulness amendment and test revision assertion recorded as register-maintenance consequences | `ECOS-F-3-2-register-amendment-record.md` A-3/A-4 governance character; `ECOS-F-3-2-execution-record.md` AC29 |
| Knowledge Platform boundary (no Corpus construction) | CONFIRMED — respected | `ECOS-F-3-2-execution-record.md` Governance Declarations |
| Serial commissioning discipline | CONFIRMED — ECOS-F:3:2 commissioned (separate authority act, this turn) and executed; disposition outstanding; no successor work unit commenced | `ECOS-F-3-2-fa-knowledge-cohort-derivation-commission.md`; `ECOS-F-3-2-execution-record.md` §Submission |
| No modification of other tranches' records | CONFIRMED — ECOS-F:3:2 records touch only Tranche-3 records, `.fugue/state/ecos/` and the registry; ECOS-F:3:1 artefacts explicitly NOT amended | `ECOS-F-3-2-register-amendment-record.md` §Non-Amendments; this reconciliation |

### Opportunities

| Opportunity | Status | Evidence |
|---|---|---|
| IC-4 envelope-evolution observations during derivation | PARTIALLY EXERCISED — revision-bump envelope-compatibility observation recorded (first IC-4-relevant input of the tranche); review itself remains deferred to the recorded review point | `ECOS-F-3-2-register-amendment-record.md` A-1; routed-item IC-4 row (this reconciliation) |
| Candidate pairings for successor capability work | RECORDED (carried) — ECOS-F:3:2 executed as catalogue cohort 1, validating the proposed six-unit catalogue shape; succession remains authority-directed | `ECOS-F-3-1-proposed-work-unit-catalogue.md`; `ECOS-F-3-2-execution-record.md` SC table |
| Derivation sequence optimisation | RECORDED — realised at 3:1 (six-unit catalogue); cohort 1 executed in the mandated order without sequencing deviation | `ECOS-F-3-2-register-amendment-record.md` A-2 (order table) |

### Risks

| Risk | Status | Evidence |
|---|---|---|
| Derivation-quality (weak derivations recreate placeholders at field level) | ACCEPTED — carried; mitigation executed for cohort 1 (per-field owning-record citations; no synthetic fields; verification battery passed); remains live for 35 remaining classes | `ECOS-F-3-2-execution-record.md` AC9–AC14; `results/ECOS-F-3-2-verification.yaml` |
| Scale (42 classes × 6 families) | ACCEPTED — reduced: 7/42 staged classes derived; 35 remain; per-cohort execution demonstrated viable | `results/ECOS-F-3-2-derivation-manifest.yaml` totals |
| Regeneration coupling | ACCEPTED — exercised and managed: register mutation occurred; regeneration OK, gate PASS empty diff, build/vet/tests/certification all pass; generator truthfulness amendment performed BEFORE regeneration (never silently) | `ECOS-F-3-2-regeneration-report.md`; `ECOS-F-3-2-register-amendment-record.md` A-3 |
| Cross-family dependency | ACCEPTED — exercised as predicted: new reference-typed edges surfaced at derivation and were recorded in work-unit evidence without amending the baseline map; no cycles introduced | `ECOS-F-3-2-fa-relationship-derivation-report.md` §Newly-Surfaced; `results/ECOS-F-3-2-derivation-manifest.yaml` newly_surfaced_reference_dependencies |
| Inheritance-routing (IC-2/IC-3 surfacing during derivation) | ACCEPTED — carried; no IC-2/IC-3 observations surfaced in cohort 1; routing paths remain recorded | IC-2/IC-3 rows (this reconciliation) |

### Contradiction Sweep

Cross-checked: `ECOS-F-3-charter.md` ↔ `ECOS-F-3-tranche-opening-determination.md` ↔ DECOR.md §§1–5 ↔ ECOS-F:3:1 commission/execution/acceptance records ↔ ECOS-F:3:2 commission/execution records ↔ `.fugue/state/ecos/active-tranche.md` ↔ `.fugue/state/ecos/tranche-map.md` ↔ INDEX refreshes 30–32. **No contradictions found.** The ECOS-F:3:2 commission matches catalogue cohort 1; the mandatory derivation order was followed; the register revision bump is a recorded work-unit act consistent with the E2-R3 expiry note; no 3:1 baseline artefact was amended; serial commissioning preserved (ECOS-F:3:3 not commissioned). Confidence posture unchanged: ECOS-F:3 remains 50 MEDIUM pending the ECOS-F:3:2 disposition determination.

### Reconciliation Summary

```text
Reconciliation performed    2026-11-19 (refresh 33; ECOS-F:3:2 execution
                            write point; user-directed)
Elements evaluated          Rulings 1 · Design 14 · Extensions 4 ·
                            Routed Items 6 · Constraints 7 ·
                            Opportunities 3 · Risks 5 (40 rows)
Dispositions (§8)           RECORDED 13 · PARTIAL 11 · DEFERRED 2 ·
                            DEFERRED→OBSERVATION 1 (IC-4) ·
                            PARTIALLY EXERCISED 1 · REJECTED 0 ·
                            SUPERSEDED 0
Statuses (§9)               Constraints CONFIRMED 7 (all carried);
                            Risks ACCEPTED-carried 5 (3 exercised)
Unresolved / silent lapses  NONE
Contradictions              NONE
DECOR anchor                ACTIVE (mid-tranche; Reconciled state not
                            entered — 35 staged classes remain;
                            ECOS-F:3:2 disposition outstanding)
IC-1                        PARTIAL DISCHARGE — 8/43 derived-or-better;
                            staged 42→35
ECOS-F:3:2                  EXECUTED — submitted for disposition;
                            no self-acceptance
Register                    revision 2 (supported [1, 2]); F-A cohort
                            derived: 93 fields, 32 invariants
Verification                regen gate / build / vet / tests /
                            certification ALL PASS
```

---

## DECOR Reconciliation — 2026-11-19 (refresh 37, at the ECOS-F:3:4 execution write point)

Reconciliation performed per fugue-governance/decor-model.md §8 at the
write point of ECOS-F:3:4 execution (`ECOS-F-3-4-execution-record.md`;
derivation evidence D-1..D-8; user-directed reconciliation). Every active
DECOR element re-evaluated; no element ignored; each item receives one §8
disposition with cited evidence. Mid-tranche reconciliation: the DECOR
anchor **remains ACTIVE** — `Reconciled` (decor-model §4/§5) is not
entered while 16 staged classes remain and the ECOS-F:3:4 disposition
determination is outstanding. New evidence from subsequent work units
updates these dispositions through recorded reconciliation; no element is
closed silently.

### Rulings

| Element | Disposition | Evidence |
|---|---|---|
| Rulings set (none recorded at activation) | RECORDED — confirmed; no ruling has been introduced since activation (ECOS-F:3:2 acceptance, ECOS-F:3:3 acceptance and ECOS-F:3:4 commission introduced none); no R-IDs invented | DECOR.md §Rulings; `ECOS-F-3-tranche-opening-determination.md` (no ruling set granted); `session-log.md` (no ruling act recorded through ECOS-F:3:4 execution) |

### Design

| Element | Disposition | Evidence |
|---|---|---|
| Mandate (CCR-STAGE-1..42 → field-level derivations; discharge IC-1) | RECORDED — unchanged and accurate; ECOS-F:3:3 and ECOS-F:3:4 executed entirely within it (F-C cohort, then F-B governance/trust/bridge + FABRIC cohorts and the S40 determination; no out-of-scope derivation) | `ECOS-F-3-3-execution-record.md` Governance Declarations; `ECOS-F-3-4-execution-record.md` AC29; `ECOS-F-3-4-register-amendment-record.md` §Unchanged Surfaces |
| O-1 discharge IC-1 | PARTIAL — advanced: 27/43 classes derived-or-better (1 implemented + 25 derived + 1 determined); staged 26→16; NOT discharged | `ECOS-F-3-4-execution-record.md` §IC-1 Position; `results/ECOS-F-3-4-derivation-manifest.yaml` ic1_position |
| O-2 complete field-level specifications | PARTIAL — three families complete: F-A (7 classes, 93 fields, 32 invariants), F-C (9 classes, 57 fields, 34 invariants), F-B + FABRIC (9 classes derived + 1 determined, 74 fields, 59 invariants); FD/FE/FF families outstanding | `results/ECOS-F-3-2-derivation-manifest.yaml`; `results/ECOS-F-3-3-derivation-manifest.yaml`; `results/ECOS-F-3-4-derivation-manifest.yaml` totals |
| O-3 record model prepared for future persistence implementation | PARTIAL — 26 classes now field-level-derived (status `field-level-derived`, generation deferred; derived-doctrine grade disclosed where owning determinations ratify doctrine without stored record tables); persistence implementation remains future commissioned work | `ECOS-F-3-4-register-amendment-record.md` §Disclosed Structural Choices; `ECOS-F-3-4-regeneration-certification-report.md` |
| O-4 architectural uncertainty reduced | PARTIAL — all four audit-identified critical-path classes (CCR-STAGE-1, 6, 15, 41) discharged; lifecycle, preservation, governance, trust, bridge and FABRIC semantics defined; FD/FE/FF uncertainty remains | `ECOS-F-3-4-execution-record.md` §IC-1 Position; `ECOS-F-3-3-acceptance-determination.md` D-5 |
| SC-1 IC-1 discharged | RECORDED — open; advanced to substantial partial discharge (16 staged remain) | `ECOS-F-3-4-execution-record.md` §IC-1 Position |
| SC-2 every staged class derived | PARTIAL — 25/42 staged references derived + 1 resolved by explicit determination (CCR-STAGE-40); 16 staged remain across FD/FE/FF | `results/ECOS-F-3-4-derivation-manifest.yaml` totals; `docs/contracts/generated/crosswalk.md` (derived 25 / determined 1 / staged 16) |
| SC-3 no class remains a placeholder | PARTIAL — FA, FC, FB and FABRIC (post-ratification) families placeholder-free (FF-A placeholder-free by recorded determination); 16 staged placeholders remain in FD/FE/FF | `lattice/contracts/families/fb-governance-trust-bridge.yaml`; `lattice/contracts/families/post-ratification-fabric.yaml` (no `field_derivation: staged` entries); crosswalk staged register |
| SC-4 dependency chains explicit | RECORDED — strengthened: six newly crystallised typed reference edges recorded with evidence (Trust-Event→Trust-Posture; Per-Leg→Alignment/Trust-Posture/Agreement; Bridge-Governance→Trust-Events; FF-C→FF-B), no cycles; 3:1 baseline map NOT amended per discipline | `ECOS-F-3-4-register-amendment-record.md` §Newly crystallised typed reference edges; `results/ECOS-F-3-4-derivation-manifest.yaml` newly_surfaced edges |
| SC-5 successor work proceeds from completed specifications | PARTIAL — governance, trust, bridge and FABRIC-operational semantics now exist as completed field-level specifications alongside lifecycle/preservation and knowledge foundations; contingent on FD/FE/FF cohorts | `ECOS-F-3-4-execution-record.md` SC table |
| Classification Contract-Capable · Model-Defining · Non-Implementation | RECORDED — confirmed; respected by ECOS-F:3:3 and ECOS-F:3:4 (derivation only; no capability implemented; generator truthfulness amendment is recorded register maintenance, not implementation) | `ECOS-F-3-4-register-amendment-record.md` (generate.go rationale); `ECOS-F-3-4-execution-record.md` AC29 |
| Exit condition (IC-1 Closed; CCR-STAGE-1..42 Derived; Knowledge Model Complete) | RECORDED — open; not yet approached (16 staged remain) but materially advanced (critical path fully discharged; 42 of 43 register references dispositioned derived-or-better/determined) | `ECOS-F-3-4-execution-record.md` §IC-1 Position |
| Non-Goals (§Non-Goals, 4 items) | RECORDED — confirmed; none breached by ECOS-F:3:3 or ECOS-F:3:4 (no Update/Delete/Query/etc.; no Collections/Relationships/Discovery/Understanding implementation; no Corpus construction) | `ECOS-F-3-3-execution-record.md`; `ECOS-F-3-4-execution-record.md` Governance Declarations |
| Initial work programme | RECORDED — updated by fact: ECOS-F:3:3 ACCEPTED as COMPLETE and CLOSED (acceptance determination recorded verbatim); ECOS-F:3:4 commissioned (separate authority act) and EXECUTED, submitted for disposition — no self-acceptance; cohorts 2 and 3 of the proposed catalogue | `ECOS-F-3-3-acceptance-determination.md`; `ECOS-F-3-4-fb-governance-trust-bridge-fabric-cohort-derivation-commission.md`; `ECOS-F-3-4-execution-record.md` §Submission; `ECOS-F-3-1-proposed-work-unit-catalogue.md` |

### Extensions (authorised streams)

| Stream | Disposition | Evidence |
|---|---|---|
| Register Derivation | PARTIAL — advanced: 9 staged entries promoted to `field-level-derived` (CCR-STAGE-8..14, 41, 42) + 1 promoted to `determined-no-derivation` (CCR-STAGE-40, explicit determination with destination); staged count 26→16; mandated orders followed (3:3 two-phase; 3:4 six-step) | `ECOS-F-3-3-register-amendment-record.md`; `ECOS-F-3-4-register-amendment-record.md` §Promotions; `docs/contracts/generated/crosswalk.md` |
| Knowledge-Layer Families | PARTIAL — FA, FC, FB and FABRIC(post-ratification operational subset) families complete; FD (discovery/exchange), FE (observation) and FF (evolution/maturity/dissonance, ex-FF-A) families untouched | `ECOS-F-3-4-register-amendment-record.md` §Unchanged Surfaces |
| Contract Derivation | PARTIAL — identity/fields/relationships/constraints/lifecycle now derived for the F-C, F-B and FABRIC cohorts (74 fields, 59 invariants, 13 verbatim closed enums, 4 derived enums disclosed with authority citations, `derived-doctrine` grade disclosed for S8/S11/S12/S13/S14); remaining families at baseline level | `ECOS-F-3-4-governance-derivation-report.md`; `ECOS-F-3-4-trust-derivation-report.md`; `ECOS-F-3-4-bridge-derivation-report.md`; `ECOS-F-3-4-fabric-derivation-determination-report.md` |
| Dependency Mapping | RECORDED — baseline intact (D1–D12 unamended); six typed reference edges crystallised at derivation and recorded in work-unit evidence (first intra-FABRIC edge FF-C→FF-B among them); no cycles; not ordering edges | `ECOS-F-3-1-dependency-map.md` (unchanged); `results/ECOS-F-3-4-derivation-manifest.yaml` |

### Routed DECOR Items (inherited obligations)

| Item | Disposition | Evidence |
|---|---|---|
| IC-1 CCR-STAGE-1..42 | PARTIAL — advanced to substantial partial discharge: 27/43 classes derived-or-better (1 implemented + 25 derived + 1 determined by explicit No-Derivation-Owed determination); staged 26→16; all four critical-path classes discharged; disposition coverage intact (every staged ref still has status, destination, path; CCR-STAGE-40 closed as determined — never silently lapsed) | `ECOS-F-3-4-execution-record.md` §IC-1 Position; `ECOS-F-3-4-fabric-derivation-determination-report.md`; `results/ECOS-F-3-4-derivation-manifest.yaml` ic1_position |
| IC-2 CC-4 naming flags | DEFERRED — carried with explicit review input: OBS-2 (FF-/FABRIC prefix collision) received mandated explicit treatment at ECOS-F:3:4 AC17 (label-discipline note verified intact after amendment; routed to IC-2; no rename, no resolution attempted — resolution is an IC-2 review outcome, not a derivation act); full IC-2 disposition remains pending | `ECOS-F-3-4-execution-record.md` AC16, AC17; `ECOS-F-3-4-register-amendment-record.md` §Unchanged Surfaces; `ECOS-F-3-1-register-audit-report.md` F-9 (OBS-2) |
| IC-3 CC-5 (C-R7, OC-5) | DEFERRED — carried; no C-R7/OC-5 alignment observations surfaced during F-C or F-B/FABRIC cohorts; remains pending derivation activity in later cohorts (FD/FE/FF) | `ECOS-F-3-3-execution-record.md` Governance Declarations; `ECOS-F-3-4-execution-record.md` Governance Declarations |
| IC-4 AQ-2 envelope evolution | DEFERRED → OBSERVATION RECORDED — second envelope-compatibility observation recorded: register revision 3→4 with `supported_revisions: [1, 2, 3, 4]`; persisted rev-1/rev-2/rev-3 records remain conformant; the certified persistence and restart-validation posture is preserved. Performed as sanctioned derivation mechanics; no envelope structure amended; review remains deferred to the recorded review point | `ECOS-F-3-4-register-amendment-record.md` §Amendment Summary; `ECOS-F-3-4-regeneration-certification-report.md` |
| IC-5 Results Capture Discipline | RECORDED — verified COMPLIANT for ECOS-F:3:3 and ECOS-F:3:4 (dedicated machine-readable results artefacts for both; all counts counted from register source, not estimated; all deliverable claims cite path + locator); remains BINDING | `results/ECOS-F-3-3-derivation-manifest.yaml`; `results/ECOS-F-3-3-verification.yaml`; `results/ECOS-F-3-4-derivation-manifest.yaml`; `results/ECOS-F-3-4-verification.yaml`; `ECOS-F-3-4-execution-record.md` AC28 |
| CA-1 Restart / Re-Read Validation | RECORDED — unchanged: CLOSED by ECOS-F:2:5, not inherited; revision-4 bump compatibility explicitly preserves the certified restart posture (rev-1/rev-2/rev-3 fixtures still supported; E-VERSION discipline intact) | DECOR.md §Routed DECOR Items (CA-1 row); `ECOS-F-3-4-regeneration-certification-report.md` |

### Constraints

| Constraint | Status | Evidence |
|---|---|---|
| Inherited programme pauses carried unlifted | CONFIRMED — all carried forward unlifted; none lifted by ECOS-F:3:3 or ECOS-F:3:4 | `.fugue/state/ecos/active-tranche.md` §Standing Pauses Carried Forward; `ECOS-F-3-4-execution-record.md` Governance Declarations |
| SD-1 PostgreSQL standing regression directive | CONFIRMED — carried; not engaged (ECOS-F:3:3 and ECOS-F:3:4 required no PostgreSQL-backed evidence; standard test-suite execution is not evidence production) | `results/ECOS-F-3-4-verification.yaml` (verification scope); `ECOS-F-3-4-regeneration-certification-report.md` (FA-ASSERTION-based certification) |
| E2-R3 expiry note (register modification via recorded work units only) | CONFIRMED — exercised correctly: register modification occurred inside recorded commissioned work units (ECOS-F:3:3, ECOS-F:3:4) with regeneration + certification evidence (IC-5), never silently | `ECOS-F-3-3-register-amendment-record.md`; `ECOS-F-3-4-register-amendment-record.md`; `ECOS-F-3-4-regeneration-certification-report.md` |
| Non-Implementation classification boundary | CONFIRMED — respected; no capability implemented; generator truthfulness amendment (fourth derivation status `determined-no-derivation`) recorded as register-maintenance consequence; FA-ASSERTION remains the sole field-level-implemented, generation: active class | `ECOS-F-3-4-register-amendment-record.md` (generate.go entry); `ECOS-F-3-4-execution-record.md` AC29 |
| Knowledge Platform boundary (no Corpus construction) | CONFIRMED — respected | `ECOS-F-3-3-execution-record.md`; `ECOS-F-3-4-execution-record.md` Governance Declarations |
| Serial commissioning discipline | CONFIRMED — ECOS-F:3:3 commissioned and executed, then ACCEPTED and CLOSED; ECOS-F:3:4 commissioned (separate authority act) and executed; disposition outstanding; no successor work unit commenced (ECOS-F:3:5..3:7 PROPOSED ONLY) | `ECOS-F-3-3-acceptance-determination.md` D-9; `ECOS-F-3-4-execution-record.md` §Submission |
| No modification of other tranches' records | CONFIRMED — ECOS-F:3:3 and ECOS-F:3:4 records touch only Tranche-3 records, `.fugue/state/ecos/` and the registry; ECOS-F:3:1 baseline artefacts explicitly NOT amended | `ECOS-F-3-4-register-amendment-record.md` §Unchanged Surfaces; this reconciliation |

### Opportunities

| Opportunity | Status | Evidence |
|---|---|---|
| IC-4 envelope-evolution observations during derivation | PARTIALLY EXERCISED — second revision-bump envelope-compatibility observation recorded (revision 3→4, four revisions supported); review itself remains deferred to the recorded review point | `ECOS-F-3-4-register-amendment-record.md` §Amendment Summary; routed-item IC-4 row (this reconciliation) |
| Candidate pairings for successor capability work | RECORDED (carried) — ECOS-F:3:3 and ECOS-F:3:4 executed as catalogue cohorts 2 and 3, further validating the proposed catalogue shape; succession remains authority-directed | `ECOS-F-3-1-proposed-work-unit-catalogue.md`; `ECOS-F-3-4-execution-record.md` SC table |
| Derivation sequence optimisation | RECORDED — realised at 3:1 (six-unit catalogue); cohorts 2 and 3 executed in mandated order without sequencing deviation; all four critical-path classes discharged in catalogue order | `ECOS-F-3-3-register-amendment-record.md` (order table); `ECOS-F-3-4-register-amendment-record.md` §Promotions |

### Risks

| Risk | Status | Evidence |
|---|---|---|
| Derivation-quality (weak derivations recreate placeholders at field level) | ACCEPTED — carried; mitigation executed for cohorts 2 and 3 (per-field owning-record citations; verbatim closed enums; honest `derived-doctrine` grade and derived-enum disclosures; trust-taxonomy divergence resolved-to-record; no synthetic fields; verification battery passed); remains live for 16 remaining classes | `ECOS-F-3-4-execution-record.md` AC13–AC15; `results/ECOS-F-3-4-verification.yaml` |
| Scale (42 classes × 6 families) | ACCEPTED — reduced: 25/42 staged references derived + 1 determined; 16 remain; three-family execution demonstrated viable | `results/ECOS-F-3-4-derivation-manifest.yaml` totals |
| Regeneration coupling | ACCEPTED — exercised and managed: register mutation occurred in both cohorts; generator extended for the fourth derivation status BEFORE regeneration (never silently); regeneration OK, gate PASS empty diff, build/vet/tests/certification all pass at revision 4 | `ECOS-F-3-4-regeneration-certification-report.md`; `ECOS-F-3-4-register-amendment-record.md` (generate.go rationale) |
| Cross-family dependency | ACCEPTED — exercised as predicted: six typed reference edges crystallised at derivation (including the first intra-FABRIC edge FF-C→FF-B) and were recorded in work-unit evidence without amending the baseline map; no cycles introduced | `ECOS-F-3-4-register-amendment-record.md` §Newly crystallised; `results/ECOS-F-3-4-derivation-manifest.yaml` |
| Inheritance-routing (IC-2/IC-3 surfacing during derivation) | ACCEPTED — exercised: OBS-2 surfaced and received mandated explicit treatment and routing to IC-2 at ECOS-F:3:4 (AC16/AC17), no rename, nothing lapsed; IC-3 not yet triggered | `ECOS-F-3-4-execution-record.md` AC16, AC17; IC-2/IC-3 rows (this reconciliation) |

### Contradiction Sweep

Cross-checked: `ECOS-F-3-charter.md` ↔ `ECOS-F-3-tranche-opening-determination.md` ↔ DECOR.md §§1–5 ↔ ECOS-F:3:1/3:2/3:3 commission/execution/acceptance records ↔ ECOS-F:3:4 commission/execution records ↔ `.fugue/state/ecos/active-tranche.md` ↔ `.fugue/state/ecos/tranche-map.md` ↔ INDEX refreshes 30–36. **No contradictions found.** Staged-count narrative is consistent across the chain (42→35→26→16); the register revision chain is consistent (1→2→3→4, all supported); the FF-B owning-ADR correction is disclosed as provenance-only and does not contradict the staged inventory's derivation mandate; the trust-taxonomy divergence is resolved-to-record, not unresolved; serial commissioning preserved (ECOS-F:3:5..3:7 not commissioned). Confidence posture: ECOS-F:3 remains 50 MEDIUM pending the ECOS-F:3:4 disposition determination; the mid-tranche reconciliation cadence itself is per decor-model §8 and introduces no lifecycle-state change.

### Reconciliation Summary

```text
Reconciliation performed    2026-11-19 (refresh 37; ECOS-F:3:4 execution
                            write point; user-directed)
Elements evaluated          Rulings 1 · Design 14 · Extensions 4 ·
                            Routed Items 6 · Constraints 7 ·
                            Opportunities 3 · Risks 5 (40 rows)
Dispositions (§8)           RECORDED 13 · PARTIAL 11 · DEFERRED 2 ·
                            DEFERRED→OBSERVATION 1 (IC-4 second input) ·
                            PARTIALLY EXERCISED 1 · REJECTED 0 ·
                            SUPERSEDED 0
Statuses (§9)               Constraints CONFIRMED 7 (all carried);
                            Risks ACCEPTED-carried 5 (4 exercised)
Unresolved / silent lapses  NONE
Contradictions              NONE
DECOR anchor                ACTIVE (mid-tranche; Reconciled state not
                            entered — 16 staged classes remain;
                            ECOS-F:3:4 disposition outstanding)
IC-1                        SUBSTANTIAL PARTIAL DISCHARGE — 27/43
                            derived-or-better (1 implemented + 25 derived
                            + 1 determined); staged 26→16; all four
                            critical-path classes discharged
ECOS-F:3:4                  EXECUTED — submitted for disposition;
                            no self-acceptance
Register                    revision 4 (supported [1, 2, 3, 4]);
                            F-B + FABRIC cohorts derived + S40 determined:
                            74 fields, 59 invariants, 13 verbatim closed
                            enums, 4 derived enums disclosed
Verification                regen gate / build / vet / tests /
                            certification ALL PASS
```
