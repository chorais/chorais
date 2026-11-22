# ECOS-F:4
# Domain Model Realisation
# Charter (Revised)

## Status

**APPROVED** — elevated from DRAFT REVISED to APPROVED by the ECOS-F:4
Charter Approval Review authority act, 2026-11-19
(`ECOS-F-4-charter-approval-review-authority-act.md`):
F4-1 amendment package complete; F4-2 aligned with the programme
baseline; F4-3 suitable for opening review. OG-1 DISCHARGED (WP-08
FUNCTIONALLY SUPERSEDED); OG-3 DISCHARGED (TA-R3 reaffirmed); OG-4
DISCHARGED (X-12 deferred to ECOS-F:5); OG-2 (IC-2) PENDING.

**NOT OPENED.** OG-2 is now DISCHARGED by the ECOS-F:4:G-2 Disposition
Determination authority act, 2026-11-19 (`IC2-1..IC2-3 adopted; IC-2
CLOSED; WBS G-2 DISCHARGED`; act at
`ECOS-F-4-G-2-ic2-disposition-authority-act.md`). All opening
dispositions OG-1..OG-4 are DISCHARGED; no P-03 opening blocker
remains outstanding. ECOS-F:4 is APPROVED AND OPENING-READY; opening
requires the separate ECOS-F:4 Opening Determination authority act.

---

Original revision-package status (historical):

DRAFT REVISED — PREPARED FOR AUTHORITY APPROVAL REVIEW.

**NOT APPROVED. NOT OPENED.**

This revised charter supersedes the Phase-9 draft charter at
`Tranche-3-Register-Completion-Knowledge-Model-Derivation/SUCCESSOR_TRANCHE_CHARTER.md`
(retained unmodified as historical evidence; that draft's provision
permitting the Authority to "amend or replace this draft entirely" is
hereby exercised as a revision, not an approval).

Opening of ECOS-F:4 requires a separate authority act comprising:

```text
Charter Approval Review

OG-1 Disposition  WP-08
OG-2 Disposition  IC-2
OG-3 Disposition  TA-R3 Retirement Acknowledgement
OG-4 Disposition  Estate-Policy-Pack Posture

Opening Determination
```

Nothing in this charter executes any of the above. No gate is
executed, no pause is lifted, no work unit is opened, and no
realisation activity begins under this document.

---

# Authority Basis

This charter is prepared under the ratified programme planning and
governance baseline established by:

```text
ECOS-F:P-01
Programme Completion Planning & Dependency Analysis
ACCEPTED & CLOSED
  D-5 Candidate Tranche Structure   RATIFIED
  D-6 Recommended Programme Roadmap RATIFIED

ECOS-F:P-02
Programme DECOR Reconciliation & Complexity Review
ACCEPTED & CLOSED
  Programme DECOR Baseline          ACTIVATED
  Programme Complexity              HIGH (execution-planning
                                    characteristic, not grounds
                                    for delay)

ECOS-F:P-03
ECOS-F:4 Charter Evaluation & Opening Readiness Review
ACCEPTED & CLOSED
  F-1  Charter requires amendment prior to opening review
  F-2  M-2 Clarification — BINDING
  F-3  Family-Cohort Execution Model — ACCEPTED AS OPENING BASIS
  OG-1..OG-4  Adopted for opening review
  CP-1        Adopted as closure basis
```

and follows the accepted and closed:

```text
ECOS-F:1  Architectural Establishment
ECOS-F:2  Persistence Portability & Provider Validation
ECOS-F:3  Register Completion & Knowledge Model Derivation
```

The active programme DECOR baseline at
`.fugue/state/ecos/programme-decor.md` is the governing programme
constraint surface for this charter.

---

# Charter Classification

```text
Tranche Class     Execution Tranche
Execution Model   Domain Model Realisation
Realisation Type  Contract-Capable, Model-Realising, Non-Runtime
Milestone Target  M-2 (clarified reading, binding per P-03 F-2)
Certification     CP-1 (adopted as authoritative closure basis)
```

This tranche realises the Register Revision 6 knowledge model as
executable Go types, validators, fixtures and test evidence. It does
not implement runtime semantic evaluation, which belongs to ECOS-F:5.

---

# Programme Alignment

| Programme Element | Relationship to ECOS-F:4 |
|---|---|
| P-EXT-01 (model realisation extension) | This tranche is the primary execution vehicle for the realisation extension |
| M-2 (43/43 dispositioned-or-better, clarified) | Closing milestone target — see Realisation Surface |
| CP-1 (Domain Model Realisation certification) | Authoritative acceptance boundary — see Acceptance Boundary |
| P-DES-01..05 | Design elements carried into scope and work-unit structure |
| P-DES-04 (WBS D-1..D-8) | Work-unit decomposition follows the ratified WBS |
| P-DES-05 (certification expansion) | CP-1 battery executes the expanded certification model |
| P-CON-01 (standing pauses) | All 13 standing pauses remain unlifted |
| P-CON-02 (serial commissioning) | Every work unit requires its own commission |
| P-CON-03 (register authority) | Register Revision 6 remains the sole derivation authority |
| P-CON-04 (gate discipline) | Gates execute only under owning-authority acts |
| P-CON-05 (SD-1 restart validation) | Mandatory at expanded corpus, per provider |
| P-CON-06 (IC-1 discharged) | IC-1 is never reintroduced through this tranche |
| P-CON-07 (no regression) | No accepted outcome may regress |
| P-RSK-01 (scale risk) | Mitigated by ECOS-F:4:0 hardening unit and family cohorts |
| P-RSK-02 (IC-2 naming) | Resolved at opening via OG-2, before realisation |
| P-RSK-05 (certification compounding) | Addressed by CP-1 staged battery |
| P-RSK-06 (baseline reconciliation) | Divergences reconciled, never silent |

---

# Realisation Surface (Scale Facts)

The ECOS-F:4 realisation surface, as established by accepted evidence:

```text
Register Revision 6        43 classes dispositioned-or-better
Unrealised classes         41 (derived; generation deferred — recorded)
Already realised           FA-ASSERTION (S1 surface; crosswalk
                           ECOS-F-3-7-register-to-type-crosswalk.md
                           realised row: 83 test functions,
                           11 fixtures, 3 providers,
                           supportedRevisions [1..6])
Determined-no-derivation   FABRIC-FF-A (ADR-0142 D-8; identity-only;
                           no stored record class; never generates)

Fields                     411 total
  FA    ECOS-F:3:2          93
  FC    ECOS-F:3:3          57
  FB    ECOS-F:3:4          74
  FD/FE ECOS-F:3:5         126
  FF    ECOS-F:3:6          61

Invariants                 255 total
  FA     32 | FC 34 | FB 59 | FD/FE 76 | FF 54

Typed references           14 typed reference fields -> 23 typed targets
                           (ECOS-F:3:6 evidence)

Enumerations               Verbatim closed enumerations:
                             FC 5 | FB 13 | FD/FE 15
                           Derived enumerations: FB 4
                           Disclosed postures: FD/FE 1
                           Recorded-not-enumerated: FF (0 closed)
```

M-2 — binding clarified reading (P-03 F-2):

```text
42 type-realised executable classes

plus

1 determined-no-derivation class (FABRIC-FF-A) verified absent
through an explicit generation guard

= 43/43 classes dispositioned-or-better
```

This reading is binding for ECOS-F:4 charter construction and CP-1
evaluation unless replaced by a formal milestone amendment.

---

# Purpose

Realise the accepted Register Revision 6 knowledge model as executable
system artefacts within the Lattice codebase — types, validators,
enumerations, typed-reference resolution, fixtures and verified tests —
at CP-1 certification quality, advancing the programme from the
inter-tranche position to milestone M-2.

---

# Scope

## Included

### Generation Pipeline

```text
Multi-class generation extension of the existing classRegistry

Per-class type generation
Per-class validator generation
Per-class fixture generation
Per-class test generation

in family-cohort order.
```

### Model Surface

```text
All 411 fields carried verbatim from register derivations
All 255 invariants carried verbatim with cited justification
Typed-reference resolution (14 fields -> 23 targets)
Enumeration surfaces honouring each cohort's recorded posture,
  including the F-F recorded-not-enumerated posture
```

### Revision Envelope

```text
supportedRevisions [1..6]
Out-of-envelope records rejected
Crosswalk and manifest synchronisation per revision advance
```

### Regeneration Hardening

```text
Byte-stability / empty-diff regeneration discipline
  at 43-class scale
Repeat-run corroboration
```

### Naming Incorporation

```text
IC-2 naming decisions incorporated as dispositioned at opening
(OG-2) — never deferred into tranche execution.
```

### Certification

```text
Corpus expansion honouring recorded postures
Provider equivalence across filesystem / sqlite / postgres
SD-1 restart validation per provider at expanded corpus
  (P-CON-05 mandatory)
Full CP-1 battery
Closing repository-truth inspection (ECOS-F:3:7 pattern)
```

## Excluded

This tranche SHALL NOT:

```text
Implement runtime semantic-invariant evaluation
  (ECOS-F:5; WBS gate G-7; ADR-0140 D-5)

Implement extended repository surfaces
  (S-4; pause-gated TA-01 D-7; ADR-0137; IA-01)

Implement identity issuance (S-5)

Construct knowledge corpus content

Implement platform binary surfaces (S-6)

Implement any runtime:
  discovery, understanding, observation, health,
  lifecycle, recovery, evolution, maturity, dissonance

Expand provider capabilities beyond the three
  certified providers

Lift any standing pause
```

unless explicitly authorised by separate authority act.

---

# Work-Unit Structure

Family-cohort execution model, accepted as opening basis (P-03 F-3).
The following sequence is binding:

```text
ECOS-F:4:0  Pipeline Extension & Regeneration Hardening
            (WBS D-1, D-3, D-4, D-5, D-6)
            Gate: regeneration battery on the existing population
            only — no new classes generated under 4:0

ECOS-F:4:1  FA Cohort Realisation (S1..S7)
            Note: FA-ASSERTION is already implemented; 4:1 realises
            the remaining FA classes

ECOS-F:4:2  FC Cohort Realisation (S15..S23)

ECOS-F:4:3  FB + FABRIC Cohort Realisation
            (S8..S14, S41, S42; S40 guarded, never generated)

ECOS-F:4:4  FD + FE Cohort Realisation (S24..S32)

ECOS-F:4:5  FF Cohort Realisation (S33..S39)

ECOS-F:4:6  Corpus Expansion, CP-1 Battery &
            Closing Truth Inspection
```

Each realisation work unit follows the unit pattern:

```text
generate -> validate -> regenerate (empty-diff) ->
gate battery -> authority disposition submission
```

Mandatory order: 4:0 through 4:6. No downstream unit may begin before
its predecessor is accepted. Every work unit requires a separate
commission (P-CON-02).

---

# Objectives

```text
O-1  Realise the Register Revision 6 model at CP-1 quality

O-2  Preserve the certified posture established by ECOS-F:1 and
     ECOS-F:2

O-3  Achieve gates PASS and byte-stability at every revision advance

O-4  Establish closing repository truth for the realised population

O-5  Advance the programme to M-2 without regressing any accepted
     outcome (P-CON-07)
```

# Required Activities

```text
A-1  Extend the generation pipeline to multi-class operation
A-2  Realise FA, FC, FB/FABRIC, FD/FE and FF cohorts in order
A-3  Implement typed-reference resolution and enumeration postures
A-4  Execute per-revision gate batteries with byte-stability proof
A-5  Expand the conformance corpus and execute provider equivalence
A-6  Execute SD-1 restart validation per provider
A-7  Execute the CP-1 battery and closing truth inspection
```

# Deliverables

```text
D-1  ECOS-F:4:0 Pipeline Extension & Hardening Report
D-2  FA Cohort Realisation Report
D-3  FC Cohort Realisation Report
D-4  FB + FABRIC Cohort Realisation Report
D-5  FD + FE Cohort Realisation Report
D-6  FF Cohort Realisation Report
D-7  CP-1 Certification Report
D-8  Register-to-Type Crosswalk (updated, non-sampled)
D-9  Closing Truth Inspection Report
D-10 Execution Records (per work unit)
```

---

# Opening-Gate Preconditions

The following dispositions are staged (not executed) and are executed
by the opening authority act, not by ECOS-F:4 work:

```text
OG-1  WP-08 — recommended disposition:
      FUNCTIONALLY SUPERSEDED
      (subject to final confirmation within the opening act)

OG-2  IC-2 — disposed before any realisation activity begins;
      naming decisions affecting generated artefacts are never
      deferred into tranche execution

OG-3  TA-R3 retirement — formally acknowledged during opening
      review; scope exclusions governed through charter scope
      rather than retired pause mechanics

OG-4  Estate-policy-pack posture — explicitly decided during
      opening review; leading candidate disposition:
      defer-to-ECOS-F:5 with recorded destination
```

No realisation activity begins before OG-1..OG-4 are dispositioned.

---

# Acceptance Boundary — CP-1

The following certification elements (P-03 D-5, accepted as the
authoritative CP-1 planning basis) are mandatory for ECOS-F:4 closure.
No closure determination shall be considered without satisfactory
evidence for all elements.

## C-1 Realisation Completeness

```text
42 classes type-realised; crosswalk verified by non-sampled
complete inspection

No architectural substitution (documentation is not executable
code; AC-6 of ECOS-F:3:7 reaffirmed)

No test inflation (planned/conceptual/future tests are not
implemented tests)

Shadow-implementation search clean (stubs, placeholders,
synthetic implementations, TODO implementations all reported)

FABRIC-FF-A verified absent through an explicit generation guard

internal/ and record/ surfaces populated-or-removed per
OBS-P01-2
```

## C-2 Byte-Stability

```text
Empty-diff regeneration gate at every revision advance
Repeat-run corroboration of deterministic generation behaviour
```

## C-3 Revision Envelope

```text
supportedRevisions [1..6] conformant
Out-of-envelope records rejected (probe evidenced)
Crosswalk and manifest synchronised per revision advance
```

## C-4 Corpus Expansion

```text
Conformance corpus expanded honouring recorded enumeration
postures, including the F-F recorded-not-enumerated posture
```

## C-5 Provider Equivalence

```text
Equivalence harness PASS on filesystem, sqlite and postgres
Pairwise outputs AGREE
```

## C-6 SD-1 Restart Validation

```text
Executed per provider at the expanded corpus:
persist -> verify -> two-phase restartcheck
Byte-identity plus SHA-256 evidence (P-CON-05 mandatory)
```

## C-7 Final Gate Battery

```text
Build / vet / test / certification PASS at Register Revision
 advancement and at closing
```

Boundary note: CP-1 proves contract realisation. Runtime semantic
invariant evaluation remains outside this tranche and belongs to
ECOS-F:5.

---

# Strong Acceptance Criteria

## Realisation Completeness

```text
ECOS-F:4-AC1   FA cohort classes possess complete executable
               realisation with verified test evidence
ECOS-F:4-AC2   FC cohort classes possess complete executable
               realisation with verified test evidence
ECOS-F:4-AC3   FB + FABRIC cohort classes possess complete
               executable realisation with verified test evidence
ECOS-F:4-AC4   FD + FE cohort classes possess complete executable
               realisation with verified test evidence
ECOS-F:4-AC5   FF cohort classes possess complete executable
               realisation with verified test evidence
ECOS-F:4-AC6   All 41 unrealised classes are realised
ECOS-F:4-AC7   FABRIC-FF-A is verified absent through an explicit
               generation guard
ECOS-F:4-AC8   No class remains partially realised
```

## Surface Fidelity

```text
ECOS-F:4-AC9   All 411 fields carried verbatim from register
               derivations
ECOS-F:4-AC10  All 255 invariants carried verbatim with cited
               justification
ECOS-F:4-AC11  Typed-reference surfaces (14 fields -> 23 targets)
               resolved and evidenced
ECOS-F:4-AC12  Enumeration surfaces honour each cohort's recorded
               posture, including recorded-not-enumerated
ECOS-F:4-AC13  No fabricated enumeration is introduced
```

## Register & Generation Integrity

```text
ECOS-F:4-AC14  Register entries remain internally consistent
ECOS-F:4-AC15  No unrelated register family is modified
ECOS-F:4-AC16  Register revision advances cleanly per cohort
ECOS-F:4-AC17  Crosswalk and manifest artefacts remain synchronised
ECOS-F:4-AC18  No regeneration drift remains
```

## Verification & Certification

```text
ECOS-F:4-AC19  Gate battery PASS at every revision advance
ECOS-F:4-AC20  Byte-stability (empty-diff) evidenced at every
               revision advance
ECOS-F:4-AC21  Out-of-envelope rejection probe evidenced
ECOS-F:4-AC22  Corpus expansion executed per C-4
ECOS-F:4-AC23  Provider equivalence evidenced per C-5
ECOS-F:4-AC24  SD-1 restart validation evidenced per C-6
ECOS-F:4-AC25  Final gate battery PASS per C-7
```

## Governance

```text
ECOS-F:4-AC26  IC-5 results-capture discipline applied throughout
ECOS-F:4-AC27  All observations possess explicit destinations;
               nothing silently lapses
ECOS-F:4-AC28  No out-of-scope capability implementation occurs
ECOS-F:4-AC29  The completion statement is demonstrably true
ECOS-F:4-AC30  IC-1 is never reintroduced (P-CON-06)
ECOS-F:4-AC31  Serial commissioning observed for every work unit
               (P-CON-02)
ECOS-F:4-AC32  All standing pauses remain unlifted (P-CON-01)
ECOS-F:4-AC33  Gates execute only under owning-authority acts
               (P-CON-04)
ECOS-F:4-AC34  Any divergence from the ratified planning baseline
               is surfaced for reconciliation, never silent
               (P-RSK-06, P-CON-07)
```

---

# Success Criteria

```text
SC-1  M-2 is achieved under the binding clarified reading
      (42 type-realised + FF-A verified absent = 43/43)

SC-2  The certified posture of ECOS-F:1 and ECOS-F:2 is preserved

SC-3  Repository truth is re-established for the realised
      population via closing truth inspection

SC-4  Foundations required by ECOS-F:5..ECOS-F:10 are available

SC-5  No accepted outcome regresses (P-CON-07)

SC-6  The programme advances toward M-3 (Semantics executable)
```

---

# Completion Condition

ECOS-F:4 shall be considered complete when:

```text
All Cohorts Realised

Register Updated

CP-1 Elements C-1..C-7 Evidenced

All Gates PASS
```

and the following statement is demonstrably true:

```text
Every class within the Register Revision 6 population
possesses either executable realisation with verified
test evidence, or an explicit determined-no-derivation
outcome verified absent through a generation guard —
leaving no architectural-only classes in the register.
```

---

# Governance Notes

```text
IC-1  DISCHARGED (ECOS-F:3:7 disposition). Never reintroduced;
      residual implementation concerns are governed through the
      recorded risk and future-tranche mechanisms (P-CON-06).

Serial commissioning remains in force. Each work unit
ECOS-F:4:0..4:6 requires its own commission (P-CON-02).

All 13 standing pauses remain unlifted (P-CON-01).

Gate discipline: gates execute only under owning-authority
acts (P-CON-04).

SD-1 restart validation is mandatory at the expanded corpus,
per provider (P-CON-05).

The ratified planning baseline governs; divergence is
reconciled, never silent (P-RSK-06, P-CON-07).

Programme complexity is HIGH and is accepted as an
execution-planning characteristic, not grounds for delay.
```

---

# Expected Outcome

Successful execution of ECOS-F:4 converts the accepted architectural
register into an executable, certified, byte-stable, provider-portable
domain model — 42 realised classes plus one guarded determined-no-derivation
class — achieving milestone M-2 under the binding clarified reading,
preserving the certified posture of ECOS-F:1 and ECOS-F:2, and
establishing the verified foundation on which behaviour and invariants
(ECOS-F:5) and all subsequent programme tranches proceed.

## End Of Charter (Revised — DRAFT, NOT APPROVED, NOT OPENED)
