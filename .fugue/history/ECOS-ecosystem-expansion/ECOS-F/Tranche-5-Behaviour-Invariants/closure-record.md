# ECOS-F:5
# Closure Record
# Behaviour & Invariants

## Status

Historical Closure Record — produced under closure authority
`ECOS-F-5-tranche-closure-determination.md` (2026-11-20). This record
interprets preserved evidence; it creates no findings, rulings or
dispositions of its own. Where it differs from an authoritative record
(authority acts, the register, generated artefacts, the tranche-map),
the record governs.

---

## Closure Authority

ECOS-F:5 — CLOSED, determined by the Authority 2026-11-20 in the
Tranche Closure Act (`ECOS-F-5-tranche-closure-determination.md`,
recorded verbatim). The act's findings: C-1 Charter Obligations
FULFILLED (ECOS-F:5:0 through 5:5 all ACCEPTED & CLOSED); C-2 CP-2
ACHIEVED (all eight components C-1..C-8 passed certification review);
C-3 M-3 ACHIEVED (M3-1..M3-5 all remain achieved and defensible under
adversarial review); C-4 Independent Validation PASSED
(ECOS-F:5:V-01); C-5 Repository Truth VERIFIED (non-sampled
inspection — no shadow implementations, no stub certifications, no
documentation-as-implementation, no dead behaviour); C-6 Governance
Boundaries PRESERVED (Schema ≠ Governance; Engines Propose, Governance
Decides intact throughout implementation, certification and
validation); C-7 Closure Blockers NONE (OBS-V01-A/B/C are observations
rather than blockers). The act determines closure "effective
immediately upon recording of this act" and records the programme
state transition `ECOS-F OPEN · ACTIVE-TRANCHE` → `ECOS-F OPEN ·
INTER-TRANCHE`.

The act carries no separate "Closure Effects" section (unlike the
ECOS-F:4 Tranche Closure Act's CE-1..CE-4); its closure authority
basis is the recorded "effective immediately upon recording" clause
together with the Programme State Transition section. The recording
and lifecycle-transition effects were therefore executed by the
executor under this authority, following the ECOS-F:1 TA-10, ECOS-F:2,
ECOS-F:3 and ECOS-F:4 closure precedent. The Authority did not open,
approve or commission any successor tranche and did not lift any
standing pause ("No successor tranche is opened by this act").

ECOS-F:5 ran in **direct-act mode**: it was opened under the ECOS-F:5
Opening Determination authority act
(`ECOS-F/ECOS-F-5-opening-determination-authority-act.md`, at the
ECOS-F root) with charter-of-record
`ECOS-F/ECOS-F-5-charter-revision-package/ECOS-F-5-charter.md`
APPROVED by the ECOS-F:5 Charter Approval Determination authority act
(AM-1..AM-3 incorporated; AM-4 not directed, not applied) — and
consequently never ran `fugue-startup`, `fugue-tranche-open` or
`fugue-reconcile` as skill executions. Its working state lived in the
tranche-map entry and the recorded authority acts. This mode was
itself authority-sanctioned and recorded at opening (the opening act's
Recording Note records both deviations); it is recorded here
transparently, not corrected retroactively.

## Closure Readiness

All closure inputs verified before transition:

```text
Work units 5:0..5:5            all executed, accepted and closed
                               (commission acts, execution records,
                               deliverables and acceptance acts recorded
                               verbatim in this directory; see the
                               input-contract note below regarding
                               ECOS-F:5:1)
Independent validation         ECOS-F:5:V-01 executed, accepted and
                               closed — CP-2 ACHIEVED, M-3 ACHIEVED and
                               Authority Boundaries Preserved confirmed
                               defensible under adversarial
                               re-examination; 0 closure blockers
CP-2                           ACHIEVED — all eight components C-1..C-8
                               PASS (ECOS-F-5-5-* deliverables)
M-3                            ACHIEVED — M3-1..M3-5 individually
                               dispositioned at 5:5 and re-validated at
                               V-01 via `cmd/semantic-matrix`
                               (Register Revision 11 / 43 classes / 259
                               invariants reproduced by a distinct
                               validation path)
Repository truth               5:5 closing truth inspection
                               (non-sampled — zero shadow
                               implementations, zero stub
                               certifications) + V-01 independent
                               adversarial inspection (shadow sweep
                               clean; no dead behaviour; no unused
                               runtime paths)
Closure risks                  ECOS-F-5-V-01-d6-closure-risk-
                               assessment.md — 0 blockers; risks R-1,
                               R-2, R-3 carried and dispositioned (see
                               §Deferred Work)
Observations                   OBS-5:5-A/B/C surfaced at 5:5
                               (discovery mode — surfaced, not
                               remediated); OBS-V01-A/B/C recorded at
                               V-01 and dispositioned by the closure
                               act
Closure readiness              explicitly verified at 5:5 (D-7:
                               CLOSURE READINESS, zero closure
                               blockers) and reaffirmed by the closure
                               act (C-7: Closure Blockers — NONE)
```

### Closure Input Contract Verification

The formal closure input contract (Tier-1/8 state records, Tier-5
reconciliation, Tier-6 ratification, Tier-7 capability assessment)
assumes the standard `fugue-tranche-open`/`fugue-reconcile` lifecycle.
ECOS-F:5, in direct-act mode, never produced those files. The
deviations are recorded as deviations — no state file that never
existed is invented (Historical Preservation Rule):

```text
Tier 1/8 (opening/active state records)
  Deviation:  no tranche-local active-tranche.md, tranche-decor.md,
              tranche-open-report.md, DECOR.md or session-log.md
              existed for ECOS-F:5 (the session log was created at
              closure, as with ECOS-F:4).
  Equivalents: ECOS-F-5-opening-determination-authority-act.md
              (opening authority, mandate, M-3/CP-2 definitions,
              standing constraints, Recording Note recording the
              direct-act deviations); the ECOS-F:5 Charter Approval
              Determination authority act (charter of record
              APPROVED); the ECOS-F-5-G7-layer-2-validation-posture-
              amendment-authority-act.md (G-7 posture); the
              tranche-map ECOS-F:5 entry (recorded working state —
              opening, work-unit and disposition updates through
              V-01).
  Precedent:  ECOS-F:4 executed the identical direct-act mode with
              the same recorded deviations; ECOS-CORE and the ECOS-F:1
              TA series preceded both.

Tier 5 (reconciliation of record)
  Deviation:  no tranche-level fugue-reconcile / DECOR refresh ran
              (ECOS-F:5 has no tranche DECOR anchor — direct-act
              mode).
  Equivalents: ECOS-F-5-5-d3-corpus-certification-report.md and
              ECOS-F-5-5-d5-repository-truth-inspection-report.md
              (non-sampled); ECOS-F-5-V-01-d5-repository-truth-
              validation-report.md (adversarial re-inspection);
              every work unit carried its own verification deliverable
              set (D-1..D-8 per commission). The V-01 D-6 closure
              risk assessment consolidated closure blockers, risks
              and observations.

Tier 6 (ratification record)
  Deviation:  no separate ratification record.
  Precedent:  ECOS-F:1's TA-09 closure determination carried the
              ratification posture; identically, the ECOS-F:5 closure
              determination (findings C-1..C-7) carries the
              ratification posture for this tranche.

Tier 7 (capability assessment)
  Deviation:  no BATCH_N_CAPABILITY_ASSESSMENT.md was produced.
  Equivalents: ECOS-F-5-5-d1-cp2-certification-report.md (CP-2
              C-1..C-8) and the ECOS-F:5:V-01 package (M-3
              validation, behaviour reality, governance boundary,
              provider/restart, repository truth) — classified
              honestly under the capability truth rule in
              §Capability Summary below; the unwired production
              invocation surface (OBS-V01-A) is recorded as
              Demonstrated/Operational, NOT promoted.
```

One further recording deviation, specific to this tranche:

```text
ECOS-F:5:1 acceptance record
  Deviation:  ECOS-F:5:1 (Layer-2 Invariant Engine) possesses a
              commission act and a full deliverable set (D-1..D-8)
              and execution record in this directory, but no
              standalone acceptance-determination act file.
  Equivalents: the acceptance is recorded in the tranche-map
              ECOS-F:5 entry (disposition update, 2026-11-20) and in
              the ECOS-F:5:2 Commissioning Authority Act's Authority
              Intent ("ECOS-F:5:1 ACCEPTED & CLOSED") — the
              commissioning chain is itself authoritative evidence
              that acceptance occurred before ECOS-F:5:2 was
              commissioned (serial commissioning was never breached).
  Rule:       not fabricated; cited where recorded.
```

All ten mandatory closure questions are answerable from the recorded
evidence; the deviations affect form, not substance.

## Historical Context

ECOS-F:5 was the fifth tranche of the ECOS-F programme (branch ECOS,
programme ECOS-ecosystem-expansion). It followed ECOS-F:1 (Tranche A,
Foundation Delivery — CLOSED WITH CONDITIONS), ECOS-F:2 (Persistence
Portability & Provider Validation — CLOSED — SUCCESSFUL, M-01
ACHIEVED), ECOS-F:3 (Register Completion & Knowledge Model Derivation
— COMPLETE, ACCEPTED & CLOSED, IC-1 DISCHARGED) and ECOS-F:4 (Domain
Model Realisation — CLOSED, CP-1 ACHIEVED, M-2 ACHIEVED). At ECOS-F:4
closure the register stood at Revision 11 with 42 implemented / 0
derived / 0 staged / 1 determined classes (426 fields, 259
invariants), a 401-fixture conformance corpus certified across three
providers — and zero runtime semantic execution: every evaluation
behaviour was architectural-only by recorded exclusion. The ECOS-F:5
charter chain (Opening Readiness Review Outcome B → Charter Evaluation
Recommendation C → ECOS-F:5:R-01 redraft → X-12 Estate Policy Pack
Disposition → Charter Approval Evaluation → Charter Approval
Determination → G-7 Layer-2 Validation Posture Amendment) chartered
the tranche to convert that realised structure into executable
semantics. The tranche opened 2026-11-20 under the ECOS-F:5 Opening
Determination authority act in direct-act mode, with M-3 (Semantics
Executable) established as the milestone and CP-2 (Behaviour &
Semantics Certification) as the certification boundary.

## Original Intent

Mandate (charter-of-record
`ECOS-F/ECOS-F-5-charter-revision-package/ECOS-F-5-charter.md`,
APPROVED; opening determination
`ECOS-F/ECOS-F-5-opening-determination-authority-act.md`):

```text
Establish and implement executable semantic behaviour over the
realised model: a layer-2 semantic-invariant evaluation engine (B-1)
and the knowledge-object family behaviours (B-2 fact-status ladder
evaluation, B-3 relationship lifecycle, B-4 collection behaviour, B-5
lifecycle state machines), trust evaluation (B-6), visibility
evaluation (B-7), the non-mutation boundary (B-12) and X-12 estate
policy pack consumption — with governance-boundary preservation
throughout.
```

Binding tranche doctrines established by the Authority during
execution: EBR-1..EBR-3 (ECOS-F:5:2 commission — Modelled Behaviour ≠
Implemented Behaviour; a behaviour exists only as executable runtime
code exercised by tests with evidenced outcomes; repository truth over
behavioural narrative) and FBR-1..FBR-5 (ECOS-F:5:3 commission — a
rule is not a behaviour; a behaviour exists only when runtime code
executes it). Milestone M-3 Semantics Executable; certification
boundary CP-2 with CP-1 as the preserved floor. Standing principles:
Register Revision 11 authoritative; Layer-1 authority unchanged;
ADR-0140 boundaries; G-7 posture; Schema ≠ Governance; Engines Propose,
Governance Decides — runtime evaluation may inform governance but may
never grant governance outcomes; all thirteen standing pauses
unlifted. Design-input obligations DI-1..DI-4 (OBS-V-01-A/B/C/F) were
mandatory inputs throughout: acknowledged, preserved, not reclassified
— with DI-4 direct tests mandatory whenever `internal/contract/gen` or
`internal/store` were modified (the trigger was never met).

## Authority Narrative

Authority shaped execution through serial commissioning discipline
held across all seven commissioned activities: each work unit was
separately commissioned, executed and submitted for acceptance;
recognition was never commission; nothing self-accepted. The Authority
strengthened the execution posture twice as the tranche progressed:
at ECOS-F:5:2 it established the Executable Behaviour Requirement
(EBR-1..3) after observing that modelling alone is insufficient, and
at ECOS-F:5:3 it established the Functional Runtime Requirement
(FBR-1..5) — both clarifications binding retroactively on 5:1 evidence
expectations and prospectively on all remaining units. At ECOS-F:5:5
the Authority granted discovery and verification authority only —
explicitly no implementation, remediation or self-acceptance authority
("ECOS-F:5:5 does not improve findings. ECOS-F:5:5 discovers
findings."). It then extended its own commissioning plan once more,
commissioning ECOS-F:5:V-01 as an adversarial independent validation
review so that CP-2 and M-3 achievement would be substantiated rather
than assumed. Throughout, governance separation was preserved
structurally: trust evaluation never granted trust, visibility
evaluation never granted visibility, fact-status evaluation never
granted governance outcomes. All thirteen standing pauses remained
unlifted; SD-1 restart validation was executed at 5:5 and
independently re-executed at V-01. What could not occur: no register
modification, no layer-1 change, no governance authority inside
layer-2, no pause lift, no successor-tranche activity.

## Lifecycle Summary

```text
2026-11-20  ECOS-F:5 OPENED under direct authority act (ECOS-F:5
            Opening Determination; charter-of-record APPROVED by the
            Charter Approval Determination; M-3 ESTABLISHED; CP-2
            defined; OG-3/OG-4 DISCHARGED; standing constraints
            reaffirmed; ECOS-F:5:0 NOT commissioned by the opening
            act)
2026-11-20  ECOS-F:5:0 Layer-2 Framework & Corpus Extension
            Establishment — executed, accepted (behaviour inventory
            9/9 reconciled against approved charter scope — B-1..B-7,
            B-12, X-12 — with owning authorities, ADR lineage,
            evaluation surfaces and acceptance destinations; layer-2
            framework definition (execution responsibilities,
            authority/evaluation boundaries, governance and
            persistence interactions, ADR-0140 D-5 and G-7
            compatibility); routed-obligation reconciliation —
            OBS-4:3-C/OBS-4:4-C duplicate routing reconciled into a
            single implementation obligation, TemporalInstant
            destination defined, X-12 execution destination explicit,
            OBS-V-01-D visible; OBS-V-01-A/B/C/F positioned as design
            inputs (Identify, Understand, Position, Trace — no
            disposition authority granted); add-only corpus-extension
            strategy; CP-2 fully positioned 8/8 components;
            exclusions E-1..E-11 HELD)
2026-11-20  ECOS-F:5:1 Layer-2 Invariant Engine — commissioned (B-1),
            executed, ACCEPTED & CLOSED (layer-2 semantic-invariant
            evaluation engine over the realised invariant corpus;
            routed-obligation enforcement; OBS-V-01-D behaviour
            assessment; behavioural corpus extension; CP-2 impacts
            assessed 8/8; CP-1 floor held at the behaviour advance;
            deliverables D-1..D-8 + execution record; acceptance
            recorded in the tranche-map entry and the ECOS-F:5:2
            commissioning act's Authority Intent — see Closure Input
            Contract Verification)
2026-11-20  ECOS-F:5:2 Knowledge-Object Family Behaviours —
            commissioned (B-2..B-5; EBR-1..3 established), executed,
            ACCEPTED & CLOSED (B-2 fact-status ladder evaluation —
            Challenge/Review/Promotion/Demotion semantics, Engines
            Propose / Governance Decides preserved; B-3 relationship
            lifecycle — two machines, twelve-rule inventory,
            governance partition; B-4 collection behaviour — six
            actions, twenty-nine-rule inventory, register-truth
            correction disclosed rather than silently normalised;
            B-5 F-C lifecycle state machines — transitions defined
            and enforced, invalid transitions rejected, deterministic
            outcomes; 1,530 production / 1,382 test lines; complete
            Rule→Code→Test crosswalk; 85/85 behaviour tests; four
            uncovered behavioural branches found and closed —
            Gap Found → Gap Tested → Battery Re-run → Evidence
            Updated; DI-4 trigger NOT MET)
2026-11-20  ECOS-F:5:3 Trust & Visibility Behaviours — commissioned
            (B-6, B-7, X-12; FBR-1..5 established), executed, ACCEPTED
            & CLOSED (trust.go — trust assessment, status-gated,
            confidence-threshold, direction and lineage-gated
            evaluation, resolution, inheritance controls, boundary
            enforcement, ADR-defined failure protections prohibiting
            symmetric and transitive trust inference; Trust Never
            Cached verified through runtime state-change tests;
            visibility.go — access evaluation, visibility
            determination, propagation, boundary evaluation,
            ambiguity handling, fail-closed posture, VIS-CLASS-
            AMBIGUITY path executable and reachable through the
            layer-1 duplicate-key posture; evaluated at access, no
            visibility path caching; estate.go — X-12 vitality/
            retention/decay policy consumption with basis-presence
            requirements, unresolved-surface recording, event-bound
            evaluation; 31 new behavioural tests → 116 behaviour
            tests; TR-CONFIDENCE-THRESHOLD and TR-DIRECTION coverage
            gaps found and closed; DI-4 trigger NOT MET)
2026-11-20  ECOS-F:5:4 Behaviour Corpus Expansion & Conformance —
            commissioned (CD-1..CD-5 coverage doctrine), executed,
            ACCEPTED & CLOSED (corpus expanded 12 → 29 fixtures
            including 22 runtime-declared fixtures; positive,
            negative, boundary, dark-path, fail-closed and ambiguity
            coverage; runtime declaration architecture — Runtime
            Action / Runtime Parameters / Runtime Expected Outcome as
            first-class certification artefacts; complete Rule →
            Runtime Code → Test → Fixture → Expected Outcome
            traceability matrix; four uncovered branches found and
            closed; corpus class-complete; CP-2 C-3 substantively
            complete, C-1..C-8 evidence prepared with C-6/C-8
            consolidation positioned at 5:5; 1,019 tests, 0 orphans,
            Register Revision 11 unchanged; DI-4 trigger NOT MET)
2026-11-20  ECOS-F:5:5 CP-2 Certification & Closing Truth Inspection —
            commissioned (Discovery & Verification mode — no
            implementation, remediation or self-acceptance
            authority), executed, ACCEPTED & CLOSED (verification
            battery VB-1..VB-10 executed fresh — build PASS, vet
            PASS, unit battery PASS (13 packages, 1,019 executions,
            239 PASS, 0 SKIP, 0 FAIL after eliminating the
            PostgreSQL-reachability skip class), behaviour battery
            116/116 PASS, registergen -verify PASS, behaviourgen
            -verify PASS, CP-1 certification PASS (floor preserved),
            provider conformance PASS, restart verification PASS,
            repository truth inspection PASS; CP-2 C-1..C-8 all PASS
            — behaviour realisation completeness (B-1..B-7, B-12,
            X-12 reconciled, no omitted or partially realised
            behaviour), semantic correctness, corpus certification,
            layer-boundary integrity, CP-1 floor revalidation,
            provider & restart certification (Filesystem, SQLite,
            PostgreSQL — three-way provider equivalence and three-way
            restart equivalence; PostgreSQL re-executed after
            operational readiness was restored, no provider excluded),
            runtime-governance verification (no grant paths),
            closing repository truth inspection (non-sampled — zero
            shadow implementations, zero stub certifications);
            M3-1..M3-5 individually dispositioned ACHIEVED; closure
            readiness CLOSURE READINESS with zero closure blockers;
            observations OBS-5:5-A/B/C surfaced, not remediated)
2026-11-20  ECOS-F:5:V-01 Independent Validation Review — commissioned
            by the Authority as an adversarial closure-confidence
            review (implements no code, remediates no findings),
            executed, ACCEPTED & CLOSED (M-3 validation PASSED —
            independent reproduction of Register Revision 11 / 43
            classes / 259 invariants via `cmd/semantic-matrix`, a
            validation path distinct from the certification evidence,
            plus a full fresh battery; behaviour reality PASSED —
            dispatch-table census: 23 action kinds, 6 chartered
            classes, no unreachable handler, no dead behaviour,
            fail-closed unsupported-action rejection; governance
            boundaries VALIDATED — adversarial searches found no
            grant path, no write path, no layer-1 migration, no
            register drift; provider & restart validation PASSED —
            401 fixtures reproduced per provider (42 accepted, 359
            rejected, 0 failed) on fresh storage roots and fresh
            processes with three-way restart equivalence; repository
            truth VALIDATED — non-sampled: zero shadow
            implementations, zero stub certifications, no
            documentation-as-implementation, no dead behaviour, no
            unused runtime paths; observations OBS-V01-A/B/C recorded
            explicitly non-blocking; 0 closure blockers)
2026-11-20  ECOS-F:5 CLOSED by the Tranche Closure Act (findings
            C-1..C-7; historical determination: the tranche that
            transformed Realised Structure into Executable Semantics;
            observation dispositions OBS-V01-A/B/C recorded; programme
            state transition ECOS-F OPEN · ACTIVE-TRANCHE → ECOS-F
            OPEN · INTER-TRANCHE; "effective immediately upon
            recording of this act"; no successor opened)
```

## Execution Summary

Seven commissioned activities executed and closed under serial
commissioning discipline (5:0 establishment, 5:1 layer-2 engine,
5:2 family behaviours, 5:3 trust/visibility/X-12, 5:4 corpus
expansion, 5:5 CP-2 certification, V-01 independent validation). The
behaviour inventory of nine entries (B-1..B-7, B-12, X-12) moved from
architectural definition to executable runtime code: B-1 as the
layer-2 semantic-invariant evaluation engine over the realised corpus
(with the `cmd/semantic-matrix` CLI surface), B-2..B-5 as the
knowledge-object family behaviours, B-6/B-7 as governance-adjacent
trust and visibility evaluation, B-12 as the non-mutation boundary and
X-12 as estate policy pack consumption — all under the EBR/FBR
executable-behaviour posture with complete Rule → Runtime Code → Test
→ Fixture → Expected Outcome traceability.

Certification posture: the verification battery reached 1,019 unit
executions (239 PASS, 0 SKIP, 0 FAIL — the PostgreSQL-reachability
skip class eliminated), 116/116 behaviour tests, a 29-fixture
behavioural corpus (22 runtime-declared) with index integrity and 0
orphans, and empty-diff determinism from `registergen -verify` and
`behaviourgen -verify` — with CP-1 re-executed and held PASS as the
certification floor at every behaviour advance and at CP-2. Provider
posture was preserved and re-proven: 401 conformance fixtures per
provider (42 accepted, 359 rejected, 0 failed) across Filesystem,
SQLite and PostgreSQL, with three-way provider equivalence and
three-way SD-1 restart equivalence re-executed fresh (fresh storage
roots, fresh processes) at V-01 — no provider excluded, PostgreSQL
re-executed after operational readiness was restored.

Coverage discipline was enforced rather than assumed: four uncovered
behavioural branches discovered during repository-truth inspection at
5:2 and four at the 5:3/5:4 boundary (TR-CONFIDENCE-THRESHOLD,
TR-DIRECTION and companions) were closed before submission —
Gap Found → Gap Tested → Battery Re-run → Evidence Updated — and the
Authority explicitly rejected certifying known uncovered behaviour.
One register-truth correction (B-4 collection inventory) was disclosed
rather than silently normalised. DI-4 was assessed at every unit
touching generation or storage; the trigger (modification of
`internal/contract/gen` or `internal/store`) was never met, so no
additional direct-test obligations arose. No scope violation was
recorded at any unit: no register modification, no layer-1 change, no
governance authority inside layer-2, no pause lift, no successor
activity.

## Reconciliation Summary

No tranche-level DECOR reconciliation ran (ECOS-F:5 has no tranche
DECOR anchor — direct-act mode). Reconciliation equivalents were
executed and accepted: per-unit verification deliverable sets (D-1..D-8
per commission); the 5:5 non-sampled closing repository truth
inspection (zero shadow implementations, zero stub certifications,
repository claims verified); the V-01 adversarial repository-truth
validation (shadow sweep clean, no dead behaviour, no unused runtime
paths); and the V-01 D-6 closure risk assessment consolidating zero
closure blockers, risks R-1..R-3 and observations OBS-V01-A/B/C.
Observations were surfaced and dispositioned rather than remediated:
OBS-5:5-A/B/C at 5:5 (PostgreSQL skip-class elimination, restartcheck
sqlite storage-root precondition, semantic duplicate-key skip guard),
OBS-V01-A/B/C at V-01 (production invocation surface, corpus
kind-coverage, storage-root precondition reproduction) — and the
closure act dispositioned OBS-V01-A/B/C explicitly (see §Deferred
Work). One disclosed register-truth correction (B-4 collection
inventory, 5:2) was accepted as disclosure, preserving repository
truth over behavioural narrative. The Authority's closure findings
C-5 and C-7 record: Repository Truth — VERIFIED; Closure Blockers —
NONE.

## Capability Summary

Classified per the closure capability truth rule — no silent
promotion:

```text
Production Proven (executed at scale, independently verified):
  - Layer-2 semantic-invariant evaluation engine (B-1) over the
    realised register — 259 invariants / 43 classes / Register
    Revision 11 reproduced independently by `cmd/semantic-matrix` (a
    validation tool distinct from the certification evidence path)
  - Certification and verification estate: fresh verification battery
    (build, vet, 1,019-execution unit battery — 239 PASS / 0 SKIP /
    0 FAIL, 116/116 behaviour tests, registergen/behaviourgen empty
    diffs, certify PASS with CP-1 floor preserved); 29-fixture
    behavioural corpus with index integrity, 0 orphans and complete
    Rule → Code → Test → Fixture → Outcome traceability
  - Persistence and provider posture preserved: 401 conformance
    fixtures per provider (42 accepted, 359 rejected, 0 failed)
    across Filesystem, SQLite and PostgreSQL; three-way provider
    equivalence and three-way SD-1 restart equivalence re-executed
    fresh at V-01

Demonstrated / Operational (exercised via tests + behavioural corpus
runtime gate — class-complete; production invocation surface not
wired, OBS-V01-A):
  - B-2 Fact-Status Ladder Evaluation (Challenge / Review / Promotion
    / Demotion semantics; engines propose, governance decides)
  - B-3 Relationship Lifecycle Behaviour (two machines, twelve-rule
    inventory, governance partition; testable independently of
    governance decisions)
  - B-4 Collection Behaviour (six actions, twenty-nine-rule
    inventory; membership, boundary, split, merge, state behaviours)
  - B-5 Lifecycle State Machines (F-C lifecycle semantics; transition
    enforcement, invalid-transition rejection, deterministic outcomes)
  - B-6 Trust Evaluation (status/confidence/direction/lineage-gated;
    symmetric and transitive trust inference prohibited; Trust Never
    Cached verified)
  - B-7 Visibility Evaluation (access evaluation, propagation,
    boundary evaluation, VIS-CLASS-AMBIGUITY fail-closed handling;
    Visibility Evaluated At Access, no path caching)
  - B-12 Non-Mutation Boundary (layer-2 evaluation never mutates)
  - X-12 Estate Policy Pack Consumption (vitality / retention / decay
    consumption; basis-presence requirements; unresolved-surface
    recording)

Not Achieved / Routed (excluded by authority or positioned, not
failed):
  - Production invocation surface for B-2..X-12 (`cmd/lattice`
    remains the declared placeholder; only B-1 has a CLI) —
    OBS-V01-A, dispositioned to successor-tranche implementation note
  - Kind-complete corpus coverage (7/23 action kinds in runtime
    fixtures; full kind coverage lives in unit tests) — OBS-V01-B,
    dispositioned to future corpus-expansion opportunity
  - Discovery & Query behaviour (B-8/B-9) — ECOS-F:6, NOT OPENED
  - Evolution-pipeline and mesh re-evaluation consumption (B-2
    residual; B-11) — ECOS-F:7 gated G-6, NOT OPENED
  - Maturity behaviour (B-10) — ECOS-F:8 gated G-4, NOT OPENED
  - B-13 — ECOS-F:12 gated G-8, NOT OPENED
```

Verification posture at closure (5:5 + V-01, Register Revision 11):
build PASS, vet PASS, unit battery PASS (1,019 executions / 239 PASS /
0 SKIP / 0 FAIL), behaviour battery 116/116 PASS, registergen -verify
PASS (empty diff), behaviourgen -verify PASS (empty diff), certify
PASS (CP-1 floor preserved), provider conformance PASS (401 fixtures
per provider × 3 — 42 accepted / 359 rejected / 0 failed), three-way
provider equivalence PASS, three-way SD-1 restart equivalence PASS,
repository truth inspection PASS (non-sampled, zero shadow
implementations, zero stub certifications).

## Strategic Outcome

Authorised objective — implement executable runtime behaviour for the
layer-2 invariant engine and the knowledge-object family, trust,
visibility, non-mutation and X-12 consumption behaviours over the
realised model, under EBR/FBR executable-behaviour posture, achieving
M-3 and CP-2 while preserving governance boundaries: **YES** (9/9
behaviour inventory entries implemented and certified; CP-2 C-1..C-8
all PASS; M-3 ACHIEVED and defensible under adversarial review;
repository truth verified non-sampled; 0 closure blockers).

Programme vision — ECOS-F's executable data model extended with
executable semantics without regressing the certified structural and
persistence posture: **YES within its contracted boundary**. The
programme progressed from Structural Truth (ECOS-F:4) to Structural
Truth + Semantic Evaluation + Executable Family Behaviour + Trust +
Visibility + X-12 Consumption — with governance authority never
migrating into behavioural code. Production invocation wiring (the
`cmd/lattice` runtime consuming these behaviours) remains explicitly
beyond-scope successor work (OBS-V01-A) — the boundary the Authority's
closure act records as an observation, not a deficiency.

## Deferred Work

Dispositioned by the closure act and the recorded risk assessment —
every item carries an explicit destination; nothing lapses:

```text
→ Successor-tranche implementation note (closure act disposition of
  OBS-V01-A):
  Production invocation surface — behaviours B-2..X-12 execute through
  tests and the behavioural corpus runtime gate; `cmd/lattice` is the
  declared placeholder. Any successor tranche consuming behaviour at
  runtime (ECOS-F:6 Discovery & Query; ECOS-F:7 Knowledge Execution)
  must account for this.

→ Future corpus-expansion opportunity (closure act disposition of
  OBS-V01-B):
  Corpus runtime fixtures are class-complete but not kind-complete
  (7/23 action kinds); remaining action-kind coverage lives in unit
  tests. Kind-complete corpus coverage would strengthen future
  certification.

→ Recorded operational behaviour, no corrective action (closure act
  disposition of OBS-V01-C / 5:5 OBS-5:5-B):
  `restartcheck` sqlite persist storage-root precondition —
  documented and fail-closed; reproduced at V-01 (OBS-5:5-C guard
  did not trigger).

→ Standing verification precondition (5:5 OBS-5:5-A / risk R-1):
  The full-skip-free battery requires a reachable local PostgreSQL
  maintenance server (`LATTICE_PG_BASE_DSN` override exists); with
  the server up, everything executes and passes. Carried forward
  with SD-1.

→ Recorded procedural item (risk R-2):
  Closure was executed against an uncommitted working tree in both
  repositories (lattice: `main` @ 0e618a9 "Initial commit" with the
  complete implementation estate untracked — cmd/, contracts/,
  internal/, tests/, docs/, go.mod, go.sum, README.md, `lattice`;
  chorais: `main` @ b2b68b5a with governance records untracked/
  modified). Repository truth was established against the tree as it
  stands; the tree state is hereby recorded and pinned by this
  closure record. Any later mutation post-dates closure evidence.

→ Design inputs DI-1..DI-4 / OBS-V-01-A/B/C/F (risk R-3 — carried
  obligations, not gaps):
  OBS-V-01-A (graph separation), OBS-V-01-B (untyped-reference
  surfaces), OBS-V-01-C (multiplicity posture) — acknowledged,
  preserved and not reclassified throughout ECOS-F:5 per the 5:0
  D-4 posture; destinations per ECOS-F:5:0 D-3/D-4 and the ECOS-F:4
  routing (Derivation Authority Review / successor awareness).
  OBS-V-01-F (DI-4 direct-test rule) — trigger never met in
  ECOS-F:5 (generator/store internals untouched at 5:2, 5:3, 5:4);
  remains BINDING for any successor work modifying
  `internal/contract/gen` or `internal/store`.

→ Excluded behaviour destinations (recorded at charter and
  disposition chains — destinations, not deferrals):
  B-8 / B-9 (Discovery & Query)          → ECOS-F:6, NOT OPENED
  B-2 residual (evolution-pipeline and   → ECOS-F:7 gated G-6,
    mesh re-evaluation consumption)        NOT OPENED
  B-11                                    → ECOS-F:7 gated G-6,
                                            NOT OPENED
  B-10 (Maturity)                         → ECOS-F:8 gated G-4,
                                            NOT OPENED
  B-13                                    → ECOS-F:12 gated G-8,
                                            NOT OPENED
  M-3 (Semantics Executable) is the recorded entry dependency of
  ECOS-F:6 and ECOS-F:7 (programme charter).

→ Derivation Authority Review (governance, not a tranche; carried
  from ECOS-F:4, unchanged by ECOS-F:5):
  stale family-header prose (OBS-4:3-D, OBS-4:4-D, OBS-4:5-B);
  OBS-4:6-A FA-cohort rollup transcription; OBS-V-01-A/B/C.
```

Full derivation at `SUCCESSOR_INPUTS.md`.

## Successor Inputs

Full derivation at `SUCCESSOR_INPUTS.md`. Draft successor-planning
charter at `SUCCESSOR_TRANCHE_CHARTER.md` — ECOS-F:6 candidate,
status DRAFT, Authority NOT APPROVED; opens nothing. The Authority's
closure act records: "Next Authority Activity: Successor Tranche
Opening Readiness Review. The Authority may now evaluate the tranche
succeeding M-3 Semantics Executable within the ratified programme
roadmap. No successor tranche is opened by this act." ECOS-F:6,
ECOS-F:7 and all other successor tranches are NOT OPENED, not
approved, not commissioned; opening requires separate authority acts
(opening readiness review, charter evaluation, opening
determination). ECOS-G, ECOS-H and ECOS-I remain NOT OPENED.

## Standing Pauses

All inherited pauses carried forward UNLIFTED through every ECOS-F:5
commission, execution and acceptance act (reaffirmed at opening and
at every work unit: "All thirteen standing pauses remain unlifted");
pauses expire only by their own recorded authority acts. The
enumerated pause list lives in programme governance records
(ECOS-F:1 active-tranche inherited pauses; TA-R3-created pauses;
ADR-RX-01 IN FORCE; post-closure cluster
execution/activation/unfencing authority ungranted; xm8 freeze
discipline; HITL-3 five-fixture reference corpus sentinel; O-R10
consensus-before-arbitration; certified-surface authority requirement
AD-ECOS-D-5-CS-01; deterministic-path byte-identity expectation;
federated six-peer-root shape and frozen API surface; protected-area
rules `docs/adr/`, `docs/design/`, `docs/architecture/`) together
with the ECOS-F-era directives and pauses: SD-1 PostgreSQL standing
regression directive (ECOS-F:2:3 D-11 — executed at ECOS-F:5:5 and
independently re-executed at V-01; PostgreSQL-availability
preposition R-1 carried forward), TA-01 D-7 sharding/relationships
pause, ADR-0137 snapshot/preservation pause, IA-01
optimistic-concurrency deferral.

## Lessons Preserved

```text
L-1  Modelled behaviour is not implemented behaviour. The EBR-1..3
     and FBR-1..5 postures made executable runtime code, executable
     tests and repository-truth evidence the only acceptance basis —
     "a behaviour exists only when runtime code executes it" — and
     the Authority explicitly favoured repository truth over
     behavioural narrative (B-4's register-truth correction was
     disclosed, never silently normalised).
L-2  Establish before implement de-risks the chain. ECOS-F:5:0's
     establishment unit (behaviour inventory, execution boundaries,
     routed-obligation reconciliation, corpus strategy, CP-2
     positioning) converted the approved charter into an executable
     baseline so that every subsequent unit executed against
     reconciled obligations rather than rediscovered ones (the
     OBS-4:3-C/OBS-4:4-C duplicate routing was reconciled once, at
     5:0, instead of twice at implementation).
L-3  Governance separation is enforced structurally, not
     rhetorically. Every evaluation surface (fact-status, trust,
     visibility, lifecycle, relationship) proposes and never grants;
     adversarial searches at V-01 found no grant path, no write
     path, no layer-1 migration, no register drift. Trust Never
     Cached and Visibility Evaluated At Access were verified through
     runtime state-change tests, not asserted.
L-4  Coverage gaps are closed, not certified around. Eight uncovered
     behavioural branches across 5:2/5:3/5:4 followed the same
     discipline — Gap Found → Gap Tested → Battery Re-run → Evidence
     Updated — and the Authority explicitly rejected observational
     acceptance of untested surfaces ("certifying known uncovered
     behaviour" rejected at 5:4).
L-5  Certification discovers findings; it does not improve them.
     ECOS-F:5:5 ran under discovery and verification authority only
     (no implementation, remediation or self-acceptance authority)
     and surfaced OBS-5:5-A/B/C rather than repairing them — and the
     subsequent independent validation (V-01) substantiated CP-2 and
     M-3 rather than assuming them, converting "certification was
     passed" into "certification deservedly passed".
L-6  Equivalence is proven by fresh re-execution, not inherited.
     Provider and restart certification was re-executed at V-01 on
     fresh storage roots and in fresh processes rather than reusing
     5:5 artefacts — the independence of the validation path is what
     made the equivalence claims defensible.
```

## Final Closure Decision

```text
ECOS-F:5 — CLOSED (2026-11-20)

Closure authority:      ECOS-F-5-tranche-closure-determination.md
Findings:               C-1 Charter Obligations FULFILLED;
                        C-2 CP-2 ACHIEVED (C-1..C-8);
                        C-3 M-3 ACHIEVED (M3-1..M3-5);
                        C-4 Independent Validation PASSED;
                        C-5 Repository Truth VERIFIED;
                        C-6 Governance Boundaries PRESERVED;
                        C-7 Closure Blockers NONE
Register position:      Revision 11 — unchanged throughout the
                        tranche (43 classes, 426 fields, 259
                        invariants)
Milestone:              M-3 Semantics Executable — ACHIEVED
Certification:          CP-2 Behaviour & Semantics — ACHIEVED
                        (CP-1 floor preserved)
Lifecycle transition:   ECOS-F OPEN · ACTIVE-TRANCHE
                        → ECOS-F OPEN · INTER-TRANCHE
Observation
dispositions:           OBS-V01-A → successor-tranche implementation
                        note; OBS-V01-B → future corpus-expansion
                        opportunity; OBS-V01-C → operational
                        behaviour record, no corrective action
Next authority
activity:               Successor Tranche Opening Readiness Review
                        (at the Authority's discretion; no successor
                        opened by the act)
ECOS-F:6, ECOS-F:7:     NOT OPENED — separate authority acts required
ECOS-G..I:              NOT OPENED
```

## End Of Closure Record
