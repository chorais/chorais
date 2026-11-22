# ECOS-F:5
# Tranche Close Summary
# Behaviour & Invariants

## Status

Executive close summary — informational, non-authoritative (FM-M1).
Produced at lifecycle transition (ACTIVE → INTER-TRANCHE) execution
2026-11-20 under closure authority
`ECOS-F-5-tranche-closure-determination.md`. This summary interprets
the accepted record; where it differs from an authoritative record
(closure determination, acceptance determinations, closure record),
the record governs.

---

## Executive Summary

ECOS-F:5 was commissioned to convert the realised structural model
delivered by ECOS-F:4 (42 implemented classes, 426 fields, 259
invariants, Register Revision 11) into executable semantics: a
layer-2 semantic-invariant evaluation engine (B-1) and the knowledge-
object family behaviours — fact-status ladder evaluation (B-2),
relationship lifecycle (B-3), collection behaviour (B-4), lifecycle
state machines (B-5) — plus trust evaluation (B-6), visibility
evaluation (B-7), the non-mutation boundary (B-12) and X-12 estate
policy pack consumption. It did so in full. Across seven serially
commissioned activities (5:0 establishment, 5:1 layer-2 engine, 5:2
family behaviours, 5:3 trust/visibility/X-12, 5:4 corpus expansion,
5:5 CP-2 certification, V-01 independent validation), all 9/9
behaviour inventory entries were implemented as executable runtime
code under the EBR/FBR executable-behaviour postures, with complete
Rule → Code → Test → Fixture → Outcome traceability, an expanded
29-fixture behavioural corpus, a fresh verification battery (1,019
unit executions / 239 PASS / 0 SKIP / 0 FAIL; 116/116 behaviour
tests), three-way provider and SD-1 restart equivalence re-executed
fresh, CP-1 preserved as the floor, CP-2 achieved (C-1..C-8 all PASS)
and M-3 (Semantics Executable) achieved and defensible under
adversarial review — with zero closure blockers. The Authority closed
the tranche CLOSED and the programme state transitioned to ECOS-F
OPEN · INTER-TRANCHE. No successor tranche is opened.

---

## What Was Intended

Charter-of-record
`ECOS-F/ECOS-F-5-charter-revision-package/ECOS-F-5-charter.md`
(APPROVED; opening determination
`ECOS-F/ECOS-F-5-opening-determination-authority-act.md`):

```text
Establish and implement executable semantic behaviour over the
realised model — the layer-2 invariant engine and the knowledge-
object family, trust, visibility, non-mutation and X-12 consumption
behaviours — with governance-boundary preservation throughout.
```

Binding doctrines established during execution: EBR-1..3 (5:2 —
Modelled Behaviour ≠ Implemented Behaviour; behaviour = executable
runtime code + executable tests + repository-truth evidence) and
FBR-1..5 (5:3 — a behaviour exists only when runtime code executes
it). Milestone M-3 Semantics Executable; certification boundary CP-2
with CP-1 as the preserved floor. Standing principles: Register
Revision 11; Layer-1 unchanged; ADR-0140; G-7; Schema ≠ Governance;
Engines Propose, Governance Decides; Trust Never Cached; Visibility
Evaluated At Access.

---

## What Was Delivered

```text
Executable semantics (all certified at CP-2, C-1..C-8 PASS):
  B-1   Layer-2 semantic-invariant evaluation engine over the
        realised corpus (CLI: cmd/semantic-matrix — 259 invariants /
        43 classes / revision 11 reproduced independently at V-01)
  B-2   Fact-Status Ladder Evaluation — Challenge / Review /
        Promotion / Demotion; engines propose, governance decides
  B-3   Relationship Lifecycle Behaviour — two machines, twelve-rule
        inventory, governance partition
  B-4   Collection Behaviour — six actions, twenty-nine-rule
        inventory (register-truth correction disclosed, accepted)
  B-5   Lifecycle State Machines — F-C semantics; transitions
        enforced, invalid transitions rejected, deterministic
  B-6   Trust Evaluation — status/confidence/direction/lineage-gated;
        symmetric and transitive inference prohibited; never cached
  B-7   Visibility Evaluation — access evaluation, propagation,
        boundary evaluation, ambiguity fail-closed; evaluated at
        access, no path caching
  B-12  Non-Mutation Boundary
  X-12  Estate Policy Pack Consumption — vitality / retention /
        decay; basis-presence requirements

Certification estate:
  29-fixture behavioural corpus (22 runtime-declared), index
    integrity, 0 orphans, class-complete
  Complete Rule → Runtime Code → Test → Fixture → Expected Outcome
    traceability matrix
  Fresh battery: build PASS, vet PASS, 1,019 unit executions
    (239 PASS / 0 SKIP / 0 FAIL), behaviour 116/116,
    registergen/behaviourgen empty diffs, certify PASS (CP-1 floor)
  Providers: 401 fixtures per provider × 3 (42 accepted / 359
    rejected / 0 failed); three-way provider equivalence; three-way
    SD-1 restart equivalence — re-executed fresh at V-01

Independent validation (ECOS-F:5:V-01, adversarial, non-sampled):
  M-3 Validation PASSED (independent semantic-matrix reproduction)
  Behaviour Reality PASSED (23 kinds / 6 classes; no unreachable
    handler, no dead behaviour, fail-closed unsupported actions)
  Governance Boundaries VALIDATED (no grant path, no write path, no
    layer-1 migration, no register drift)
  Provider & Restart Equivalence PASSED
  Repository Truth VALIDATED (zero shadow implementations, zero stub
    certifications, no documentation-as-implementation)
  Closure blockers: NONE
```

---

## Key Decisions

```text
K-1  Serial commissioning discipline held across all seven activities,
     including the out-of-plan validation review: each unit separately
     commissioned, executed, submitted; no self-acceptance.

K-2  The Authority strengthened the execution posture mid-tranche:
     EBR-1..3 at 5:2 (Modelled Behaviour ≠ Implemented Behaviour,
     applied retroactively to 5:1 evidence expectations) and FBR-1..5
     at 5:3 (a behaviour exists only when runtime code executes it).

K-3  Repository truth governed over behavioural narrative: the B-4
     register-truth correction was disclosed rather than silently
     normalised (explicitly noted positively by the Authority).

K-4  Coverage gaps were closed, not certified around: eight uncovered
     behavioural branches across 5:2/5:3/5:4 followed Gap Found →
     Gap Tested → Battery Re-run → Evidence Updated; the Authority
     rejected observational acceptance of untested surfaces.

K-5  ECOS-F:5:5 ran under discovery and verification authority only —
     no implementation, remediation or self-acceptance authority —
     and surfaced OBS-5:5-A/B/C rather than repairing them.

K-6  The Authority commissioned the adversarial V-01 review before
     closure so CP-2 and M-3 would be substantiated rather than
     assumed; equivalence claims were re-proven on fresh storage
     roots and fresh processes rather than inherited.

K-7  Closure was executed under the explicit Tranche Closure Act with
     findings C-1..C-7; the act carries the ratification posture
     (ECOS-F:1 TA-09 precedent), and the direct-act mode's
     input-contract deviations were recorded as deviations, never
     fabricated away.
```

---

## What Changed

```text
Programme state:  ECOS-F OPEN · ACTIVE-TRANCHE (active tranche
                  ECOS-F:5) → ECOS-F OPEN · INTER-TRANCHE (no active
                  tranche)
Register:         Revision 11 — unchanged throughout (43 classes,
                  426 fields, 259 invariants preserved)
Semantics:        9/9 behaviour entries architectural → executable
                  runtime code (engine + family + trust + visibility
                  + non-mutation + X-12 consumption)
Certification:    CP-1 floor preserved and re-verified; CP-2
                  established and achieved (C-1..C-8)
Milestone:        M-3 defined at opening → ACHIEVED and defensible
                  under adversarial review
Corpus:           12 → 29 fixtures (22 runtime-declared), runtime
                  declaration architecture established
Milestone state:  Structural Truth → Structural Truth + Semantic
                  Evaluation + Executable Family Behaviour
Working state:    ECOS-F:5 had no tranche-local state files (direct-
                  act mode); nothing to preserve or retire — recorded
                  as a closure input-contract deviation with
                  equivalents
```

---

## Residual Work

All dispositioned items carry explicit recorded destinations (closure
record §Deferred Work; `SUCCESSOR_INPUTS.md` SI-1..SI-6):

```text
→ Successor-tranche implementation note (OBS-V01-A): production
  invocation surface for B-2..X-12 not wired; `cmd/lattice` is the
  declared placeholder
→ Future corpus-expansion opportunity (OBS-V01-B): corpus kind
  coverage 7/23 kinds; full kind coverage in unit tests
→ Recorded operational behaviour (OBS-V01-C): restartcheck sqlite
  storage-root precondition — documented, fail-closed, no corrective
  action
→ Standing verification precondition (R-1 / OBS-5:5-A): PostgreSQL
  availability for the full-skip-free battery; carried with SD-1
→ Carried obligations (R-3 / DI-1..DI-4): OBS-V-01-A/B/C/F design
  inputs; DI-4 direct-test rule BINDING for generator/store work
→ Excluded behaviour destinations: B-8/B-9 → ECOS-F:6; B-2 residual
  and B-11 → ECOS-F:7 gated G-6; B-10 → ECOS-F:8 gated G-4; B-13 →
  ECOS-F:12 gated G-8 — all NOT OPENED
→ Derivation Authority Review (governance, not a tranche): carried
  from ECOS-F:4, unchanged by ECOS-F:5
```

---

## Ownership Transfers

```text
Closure evidence package     → this tranche directory (ECOS-F history
                             root): closure determination, closure
                             record, close summary, closure report,
                             successor artefacts, all work-unit
                             commissions/records/acceptance acts
Successor obligations        → SUCCESSOR_INPUTS.md (SI-1..SI-6) —
                             every routed/dispositioned item with
                             source, explanation, destination,
                             rationale
ECOS-F:6 candidate charter   → SUCCESSOR_TRANCHE_CHARTER.md — DRAFT,
                             Authority NOT APPROVED; opens nothing
Standing pauses              → carried forward UNLIFTED (all thirteen;
                             see closure record §Standing Pauses) —
                             pauses expire only by their own
                             recorded authority acts
Programme continuity         → .fugue/state/ecos/ (tranche-map.md,
                             prior-tranche.md, programme-inputs.md,
                             programme-open-report.md, ecos-readiness/)
```

---

## Successor Inputs

The Authority's closure act records: "Next Authority Activity:
Successor Tranche Opening Readiness Review. The Authority may now
evaluate the tranche succeeding M-3 Semantics Executable within the
ratified programme roadmap. No successor tranche is opened by this
act." ECOS-F:6, ECOS-F:7 and all other successors are NOT OPENED, not
approved, not commissioned; opening requires separate authority acts
(opening readiness review, charter evaluation, opening
determination). ECOS-G, ECOS-H and ECOS-I remain NOT OPENED. No
successor activity was performed under ECOS-F:5 authority.
