# ECOS-F:P-03 — ECOS-F:4 Charter Evaluation & Opening Readiness Review

## Status

**Submitted for Authority disposition.**

Commissioned by the ECOS-F:P-03 Commission. This review grants **no
opening authority** and **no implementation authority**. It produces
assessments and staged recommendations only. ECOS-F:4 remains NOT
APPROVED and NOT OPENED. Every recommendation in this document requires
a separate recorded authority act (serial commissioning discipline,
P-CON-02).

## Commission Basis

Commissioned under the ECOS-F:P-03 Authority Direction following:

```text
ECOS-F:P-01  ACCEPTED & CLOSED — programme planning baseline ratified
ECOS-F:P-02  ACCEPTED & CLOSED — programme DECOR baseline activated
```

The purpose of this review is to determine whether the draft ECOS-F:4
charter remains sufficient following acceptance of ECOS-F:P-01,
activation of the programme DECOR baseline, establishment of the
ECOS-F:4..13 roadmap and confirmation of HIGH programme complexity —
that is, whether the charter reflects the programme the Authority now
knows it has, rather than the programme inferred at ECOS-F:3 closure.

## Comparison Authority

Per AC-1, the comparison authority for this review is the **active
programme DECOR baseline**:

`.fugue/state/ecos/programme-decor.md` (ACTIVE, activated 2026-11-19 by
the ECOS-F:P-02 Acceptance Determination; elements P-DES-01..05,
P-EXT-01..03, P-CON-01..07, P-OPP-01..04, P-RSK-01..06).

## Inputs Reviewed

```text
Draft charter      Tranche-3-Register-Completion-Knowledge-Model-Derivation/
                   SUCCESSOR_TRANCHE_CHARTER.md (97 lines, DRAFT / NOT APPROVED)
Programme DECOR    .fugue/state/ecos/programme-decor.md
P-01 deliverables  ECOS-F-P-01-programme-completion-planning/
                   D1-capability-inventory.md
                   D2-capability-dependency-graph.md
                   D3-register-to-capability-mapping.md
                   D4-remaining-work-breakdown.md (WPs + gates G-1..G-8)
                   D5-candidate-tranche-structure.md
                   D6-recommended-programme-roadmap.md (M-2..M-9/M-11, CP-1..CP-F, RK-1..5)
P-02 reassessment  ECOS-F-P-02-programme-decor-reconciliation/
                   ECOS-F-P-02-programme-decor-reassessment.md
ECOS-F:3 record    Tranche-3 register (Revision 6), ECOS-F:3:1..3:7 records,
                   ECOS-F-3-IC1-disposition-determination.md,
                   ECOS-F-3-7-ic1-disposition-recommendation.md (R-1..R-7),
                   ECOS-F-3-4-fabric-derivation-determination-report.md (FF-A)
Tranche A record   ECOS-F-TA-01-tranche-a-opening-execution-record.md
Standing pauses    .fugue/state/ecos/prior-tranche.md (§Standing Pauses)
```

All repository and archive evidence cited below was re-verified by
direct inspection during this review (2026-11-19).

---

# D-1 Charter Conformance Assessment

Assessed against the programme DECOR baseline (P-DES-01..05, P-EXT-01..03,
P-CON-01..07, P-RSK-01..06, M-2, CP-1) and the ratified planning
baseline (P-01 D-5/D-6).

## Compliant Sections

| Charter Section | Conformance | Evidence |
|---|---|---|
| Candidate Mandate (L27-33): realise 41 field-level derived classes as executable Go artefacts in registered dependency order | Conforms to P-EXT-01 ("Domain Model Realisation") and P-DES-05 (executable realisation of the derived knowledge model against the certified store seam, regenerated per revision) | charter L27-33; programme-decor.md P-EXT-01, P-DES-05 |
| Candidate Objective (L35-40): Revision 6 → executable truth without regressing ECOS-F:1/2 certified posture | Conforms to P-DES-03 (each tranche achieves its milestone and certification point) and preserves the ECOS-F:2 certification chain | charter L35-40; P-DES-03 |
| Governance Notes (L89-95): IC-1 non-reintroduction | Conforms exactly to P-CON-06 | charter L89-92; P-CON-06 |
| Governance Notes (L93-94): serial commissioning | Conforms to P-CON-02 | charter L93-94; P-CON-02 |
| Non-scope list (L54-60): runtime semantic-invariant evaluation, extended repository surfaces, identity issuance, corpus content, platform binary | Directionally conforms — consistent with ECOS-F:5..10 boundaries in P-01 D-5 and the standing pauses (P-CON-01) | charter L54-60; P-01 D5; P-CON-01 |
| Exit condition (L79-85): ECOS-F:3:7-pattern closing repository-truth inspection | Conforms to the ECOS-F:3:7 precedent and CP-F's repository-truth discipline | charter L79-85; ECOS-F-3-7-* records; P-DES-03 |

## Outdated Sections

| Charter Section | Defect | Programme Baseline Requirement |
|---|---|---|
| Whole charter | No milestone references. The exit condition does not cite M-2 or CP-1 | P-EXT-02: "future charters align objectives, acceptance criteria and milestone references" — mandatory alignment unless formally amended |
| Whole charter | No DECOR element references: nothing reconciles against P-DES-01/04, P-CON-04/05/07, P-RSK-01/05 | P-CON-04 (gates discharged by owning authorities), P-CON-05 (SD-1 mandatory), P-CON-07 (no alteration of accepted outcomes); P-RSK-01/05 are ECOS-F:4-specific risks requiring reconciliation |
| Candidate Inputs (L63-75) | Inputs stop at ECOS-F:3 closure artefacts. The ratified planning baseline (P-01 D-5/D-6), programme DECOR (P-02) and WBS are absent as inputs | P-EXT-01: the ratified structure is the planning baseline; P-DES-04: 63 WPs per D-4 |
| Governance Notes (L95) | "SD-1 carries forward" is stated but not operationalised as a mandatory re-execution obligation at the expanded corpus | P-CON-05: SD-1 restart chain re-execution is mandatory on every store-semantics change — never assumed. Multi-class generation at 43-class scale is a store-semantics change |

## Missing Sections

| Missing Content | Why It Is Required |
|---|---|
| Scale facts: 411 fields / 255 invariants across the 41 unrealised classes | The charter states only "41 field-level derived classes" (L29). P-02 confirmed programme complexity HIGH partly from implementation volume; the opening review must confront the field/invariant surface explicitly (P-RSK-01, P-RSK-05) |
| Revision-envelope support: generated artefacts must remain conformant across register revisions 1..6, with out-of-envelope revisions rejected | WBS D-3 (P-01) requires backward-compatibility across the full envelope; ECOS-F:3 maintained revisions 1..5 compatibility at each advance |
| Typed-reference resolution: 14 typed reference fields / 23 typed targets (ECOS-F:3:6 cohort alone) must resolve to concrete generated Go references | Register derivation established typed edges (ECOS-F:3:6 F-5); realisation must generate them, not prose them |
| Enumeration surfaces, including the F-F open posture: 13 verbatim closed + 4 derived (3:4), 15 verbatim + 1 disclosed posture (3:5), 0 closed with recorded-not-enumerated posture (3:6) | Generation must preserve the recorded-not-enumerated posture for F-F classes — no closed enum may be fabricated where authority recorded an open surface |
| Regeneration byte-stability expectation at 43-class scale | P-RSK-05: unproven until CP-1; the charter's gate list (L51-52) does not name empty-diff regeneration discipline or repeat-run corroboration |
| IC-2 incorporation: OBS-2 (FF-/FABRIC prefix collision), OBS-FF-1 (IA-07/IA-09 designation tension), OBS-FF-2 (singular grant vs IA-09 plural rendering) are routed to IC-2 and affect generated naming | P-CON-04: gates must be discharged before the work they gate proceeds; WBS G-2 explicitly requires IC-2 review "before realisation proceeds past D-7" (D4-remaining-work-breakdown.md L120-122) |
| FABRIC-FF-A no-code guard: CCR-STAGE-40 is determined-no-derivation (ADR-0142 D-8 grants identity semantics only; no stored record class, no field surface) — generation must NOT emit a class for it | ECOS-F-3-4-fabric-derivation-determination-report.md L52-55, L60-64. A generation pipeline extended to "the full register population" (charter L33) would fabricate a non-ratified class unless explicitly guarded |
| Work-unit decomposition and execution model | Serial commissioning requires a commissioned unit structure; none is proposed |
| Opening-gate preconditions (WP-08, IC-2, TA-R3, X-12) | P-CON-04; P-RSK-02 (recommendation to discharge G-1/G-2 at ECOS-F:4 opening recorded in D-6) |
| Charter classification (planning/execution boundaries, pause interactions, certification expectations) | Required for a HIGH-complexity programme tranche opening |

## Inconsistent Sections

| Inconsistency | Detail |
|---|---|
| Candidate Name (L24-25) vs ratified baseline | Charter: "Implementation Realisation (Candidate)". Ratified baseline (P-01 D-5, P-EXT-01): "Domain Model Realisation". The opening act must align the name or formally record the divergence — silent divergence is precluded by P-RSK-06 |
| Exit condition (L79-85) vs M-2 | See the milestone finding below |

## Latent Milestone Finding — M-2 Phrasing vs FABRIC-FF-A (surfaced, not resolved)

P-DES-02 records M-2 as **"43/43 classes type-realised"** (programme-decor.md
L31; origin: P-01 D-6 milestone table). However, Register Revision 6
records CCR-STAGE-40 (FABRIC-FF-A) as **determined-no-derivation**:
ADR-0142 D-8 grants FF-A fabric identity semantics only, no stored
record class is ratified, no field surface exists, and no future
derivation obligation attaches
(ECOS-F-3-4-fabric-derivation-determination-report.md L52-64).

A literal reading of M-2 ("type-realised") is therefore **unsatisfiable
by design**: FF-A can never possess generated types. The correct reading
— consistent with the register distribution "1 Implemented · 41 Derived ·
1 Determined · 0 Staged" — is:

```text
M-2 = 42/43 classes type-realised
    + 1/43 determined class verified as intentionally absent from
      generated code (no-code guard in place, no silent omission)
    = 43/43 classes dispositioned-or-better
```

This is presented as a **clarification item for the opening authority
act**, not a redefinition. M-2 is a ratified programme milestone
(P-01 ratification D-2; P-EXT-02); this review does not amend it. The
opening act should record the clarified reading (or amend M-2 formally)
so that CP-1 evidence is measured against an explicit, satisfiable
target rather than a phrasing artefact.

---

# D-2 Scope Validation

Whether the charter accurately reflects the known realisation surface.

| Scope Element | Baseline Fact | Charter State | Verdict |
|---|---|---|---|
| Unrealised classes | 41 field-level derived classes requiring realisation (1 implemented FA-ASSERTION, 1 determined FF-A) | Stated correctly (L29) | Represented |
| Corpus expansion | Conformance corpus expands from 11 FA-ASSERTION fixtures to per-class fixtures | Stated directionally (L50) | Represented |
| Field surface | **411 fields** across the 41 classes | Absent | **Underrepresented** |
| Invariant surface | **255 invariants** across the 41 classes | Absent | **Underrepresented** |
| Revision envelope | Generated artefacts conformant across revisions 1..6; out-of-envelope rejected | Absent | **Underrepresented** |
| Typed references | Typed-reference fields and targets must generate as concrete Go references | Absent | **Underrepresented** |
| Enumeration surfaces | Closed verbatim / derived / recorded-not-enumerated postures carried into generation | Absent | **Underrepresented** |
| FF-A no-code guard | Determined class must not generate | Absent | **Underrepresented** |
| SD-1 re-execution | Mandatory restart chain at expanded corpus, per provider | Named but not operationalised (L95) | **Underrepresented** |
| Provider equivalence + restart | Pairwise equivalence and restart validation at the expanded corpus | Absent (implied by "certification gates", L51-52) | **Underrepresented** |
| Regeneration byte-stability | Empty-diff regeneration at 43-class scale, repeat-run corroboration | Absent | **Underrepresented** |

**Conclusion:** the charter's scope is directionally correct but
materially underrepresents the realisation surface in eight specific
respects. None invalidates the mandate; all are amendable.

---

# D-3 Work-Unit Structure Review

The commission asks which execution model is safest: family-oriented
batches, dependency-oriented batches, or register-stage batches.

## Recommendation

**Family-cohort batches, in the ECOS-F:3-proven derivation order, with a
pipeline-hardening front unit and a verification/certification closing
unit.** This is an evidence-based recommendation, not a commission.

## Evidence

1. **Proven pattern.** ECOS-F:3 executed five family cohorts in the
   order FA (3:2) → FC (3:3) → FB+FABRIC (3:4) → FD+FE (3:5) → FF (3:6),
   each in dependency order with a full per-batch gate battery
   (regeneration, build, vet, tests, certification) and per-batch
   acceptance determinations. Every cohort closed with zero
   contradictions, zero silent lapses and preserved certification
   (ECOS-F-3-x acceptance determinations, F-7/F-9 findings).
2. **Stage–family alignment.** The register's staging references map
   onto families (S1..S7 → FA; S8..S14 → FB; S15..S23 → FC; S24..S32 →
   FD/FE; S33..S39 → FF; S40..S42 → FABRIC). Register-stage batches and
   family batches are therefore nearly identical partitions; the family
   framing additionally matches the DECOR language (P-EXT-01 families)
   and P-OPP-03 ("batch grouping of work packages within ECOS-F:4 by
   family — extending the ECOS-F:3:1 batching practice to type
   realisation").
3. **Strict per-class dependency order is governance-infeasible.** 41
   serial single-class units under serial commissioning (P-CON-02)
   would require ~41 separate authority acts for ECOS-F:4 alone,
   without adding dependency safety beyond what the registered family
   order already provides.
4. **Scale-risk distribution.** P-RSK-01 (first multi-class generation
   cohort) is mitigated by distributing generation across seven
   dependency-respecting batches rather than one monolithic push, and
   by a hardening front unit (RK-1 mitigation pattern).

## Proposed Decomposition (for authority consideration — recognition is not commission)

```text
ECOS-F:4:0  Pipeline Extension & Regeneration Hardening
            Extend classRegistry beyond FA-ASSERTION (WBS D-1);
            multi-class generation; revision-envelope [1..6] support;
            typed-reference and enumeration surface generation;
            FF-A no-code guard; byte-stability hardening (WBS D-6).
            Gate: regeneration battery on existing population only.

ECOS-F:4:1  FA Cohort Realisation        S1..S7
ECOS-F:4:2  FC Cohort Realisation        S15..S23
ECOS-F:4:3  FB + FABRIC Realisation      S8..S14, S41, S42 (S40 guarded)
ECOS-F:4:4  FD/FE Cohort Realisation     S24..S32
ECOS-F:4:5  FF Cohort Realisation        S33..S39
            Each batch: generate → validate → regenerate (empty-diff)
            → gate battery (build, vet, test, certification).

ECOS-F:4:6  Corpus Expansion, CP-1 Battery & Closing Truth Inspection
            Per-class fixtures; provider equivalence; SD-1 restart
            chain per provider; ECOS-F:3:7-pattern repository-truth
            inspection over the realised population.
```

The cohort order preserves the registered dependency order (matching
the ECOS-F:3:1 sequencing baseline as extended by crystallised edges
through 3:6). The F-F cohort (4:5) retains its open
recorded-not-enumerated posture throughout generation.

---

# D-4 Opening-Gate Package

**Staged recommendations only. None of the dispositions below are
executed by this review.** Each disposition is an authority act reserved
to the ECOS-F:4 opening determination (P-CON-02, P-CON-04).

## Gate-Label Disambiguation

The commission's labels (G-1/G-2/G-3) collide with the WBS gate register
(P-01 D-4, L116-126: G-1..G-8, where **WBS G-3** is the ACA-08
record-status grant — an unrelated later gate). To prevent cross-reference
errors in the opening act, this package uses **OG-** labels:

| Opening Gate | Commission Label | WBS Label | Subject |
|---|---|---|---|
| OG-1 | G-1 | WBS G-1 | WP-08 outstanding disposition |
| OG-2 | G-2 | WBS G-2 | IC-2 review and determination |
| OG-3 | G-3 | — (TA-R3) | TA-R3 trigger-complete exclusion disposition |
| OG-4 | — (omitted from P-02 list) | — (D-6 G0) | X-12 estate policy pack posture |

OG-4 is **surfaced here** because the ECOS-F:P-02 opening-review list
omitted it, while D-6 G0 and ACA-12 A8 record it as a required
pre-implementation decision. Surfacing an omission is not executing it.

## OG-1 — WP-08 Disposition (recommendation: SUPERSEDED, no execution owed)

Provenance: Tranche-A charter §7 authorised "Integration Test Execution —
full lifecycle suite on real store" as WP-08 (TA-01 D-6). The TA-01
execution record confirms the posture: **"WP-02…WP-08 AUTHORISED, PENDING
(serial, TA-R4)"** (ECOS-F-TA-01-tranche-a-opening-execution-record.md
L141-147). WP-08 was never executed and never dispositioned; WBS G-1
records that it "needs explicit authority act" (D4 L117-118).

Recommendation: record WP-08 as **functionally superseded**. ECOS-F:2
delivered the conformance harness and certification battery covering
full lifecycle verification on real stores — including the live
PostgreSQL path under the SD-1 directive (mandatory two-phase
restartcheck, byte-identity and SHA-256 verification) — which
substantively performs what WP-08 authorised. No execution of the
legacy WP-08 is owed; battery discipline is inherited forward through
CP-1 (D-5 below). The opening act records the supersession and closes
WBS G-1.

## OG-2 — IC-2 Review and Determination (recommendation: dispose at opening, before batch realisation)

Provenance: IC-2 originated in ECOS-F:1 as the CC-4 naming /
instrument-form review item and was carried through ECOS-F:2 with no
observations. ECOS-F:3 routed three items to it:

- **OBS-2** — FF-/FABRIC prefix collision (routed at ECOS-F:3:4,
  AC16/AC17; no rename executed).
- **OBS-FF-1** — IA-07/IA-09 designation tension vs C-R4 (routed at
  ECOS-F:3:6 clarification determination record).
- **OBS-FF-2** — singular grant vs IA-09 plural rendering (routed at
  ECOS-F:3:6).

Boundary: OBS-4 (→ register maintenance), OBS-FE-1..3 (→ staged
provenance corrections) and OBS-37-1..3 (→ ECOS-F:4 realisation
inventory) are **not** IC-2 items and must not be swept into the review.

Recommendation: the opening act disposes IC-2 explicitly — each
observation receives a determination (retain-or-rename, with recorded
regeneration consequences) **before** batch realisation begins. Naming
decisions change generated identifiers; deciding them after generation
would force rework across cohorts (RK-1 exposure). No observation may
be silently carried (P-CON-04). WBS G-2 requires disposition "before
realisation proceeds past D-7" (D4 L120-122) — the opening act should
dispose it at G0 rather than mid-tranche.

## OG-3 — TA-R3 Trigger-Complete Exclusion Disposition (recommendation: record retirement stands)

Provenance: Tranche-A ruling TA-R3 placed §4 exclusions under standing
pause "until the assertion persistence path is proven". The pause was
**retired at ECOS-F:1 closure** (TA-10 D-4: "These pauses shall be
retired from active tranche control"; clarification: "Retirement of a
pause is not equivalent to authorisation of work") and the retirement
was **confirmed at ECOS-F:2 opening** (TA-11 D-8).

Recommendation: the opening act formally records that (a) the TA-R3
retirement stands and its trigger condition is satisfied (the assertion
persistence path was proven and certified in ECOS-F:2); (b) the
formerly excluded surfaces (discovery runtime, understanding runtime,
governance runtime, collections, relationships, federation, mesh,
placement, recovery, background processing) remain **out of ECOS-F:4
scope through the charter's non-goals**, not through pauses — they are
distinct from the 13 standing pauses recorded in P-CON-01, none of
which are TA-R3-derived; and (c) R-5 lifecycle scheduling remains
TA-R3-paused per the WBS. This is a recording act, not a pause lift
and not a scope grant.

## OG-4 — X-12 Estate Policy Pack Posture (recommendation: decide-or-defer with destination at opening)

Provenance: X-12 (estate policy pack — decay thresholds, retention,
vitality) is recorded as a "required pre-implementation decision"
(FC-05; ACA-11 A8), and is deliberately estate policy rather than
architecture (F12-OQ3 posture).

Recommendation: the opening act records the ECOS-F:4 posture explicitly.
This review's assessment: **ECOS-F:4 generation is policy-free** — the
pipeline derives contracts, validators and persistence mappings from
ratified register data and does not consume decay/retention/vitality
policy — so a deferral with an explicit destination (ECOS-F:5 behaviour
work, where policy first becomes load-bearing) is defensible. Either a
decision or a deferral-with-destination is owed at opening per D-6 G0;
silence is not an option.

---

# D-5 CP-1 Certification Plan

What must be proven for M-2 to be considered achieved (per the clarified
reading: 42 realised + FF-A verified-absent = 43/43 dispositioned-or-better).

## C-1 Realisation Completeness

- Every one of the 42 derivable classes possesses executable generated
  artefacts: types, field validators, invariants, persistence mappings.
- Full-population (non-sampled) register-to-type crosswalk, applying the
  ECOS-F:3:7 pattern: every claimed implementation linked to concrete
  repository location; documentation is not executable code; no
  architectural substitution (ECOS-F-3-7 evidence discipline).
- FF-A: verified absence — no generated class, with the no-code guard
  itself evidenced in the generation source.
- Shadow-implementation search clean: no TODO implementations, stub
  repositories, placeholder constructs or temporary compatibility
  layers (ECOS-F:3:7 D-8 pattern).
- `internal/` / `record/` surfaces fully populated or explicitly
  removed (OBS-P01-2 posture).

## C-2 Regeneration Byte-Stability at 43-Class Scale

- Regeneration gate PASS with **empty diff** across the full population.
- Repeat-run output corroboration (deterministic generation), extending
  the ECOS-F:3:5/3:6 corroboration precedent to realised artefacts
  (P-RSK-05 discharged at CP-1).

## C-3 Revision Envelope Integrity

- Generated artefacts conformant against register revisions **1..6**;
- revision 99 (or equivalent out-of-envelope probe) **rejected**;
- crosswalk and manifest artefacts synchronised at every revision
  advance during the tranche.

## C-4 Conformance Corpus Expansion

- Corpus expands from 11 FA-ASSERTION fixtures to per-class fixtures
  covering the realised population (accepting recorded-not-enumerated
  postures for F-F open surfaces).

## C-5 Provider Equivalence

- Conformance harness PASS on all certified providers (filesystem,
  sqlite, postgres).
- Pairwise provider equivalence **AGREE** corpus-wide.

## C-6 Restart Validation (SD-1 — mandatory, never assumed, P-CON-05)

- SD-1 restart chain re-executed per provider at the expanded corpus:
  persist → verify → two-phase restartcheck with byte-identity and
  SHA-256 verification. Not inferred from prior certification.

## C-7 Final Gate Battery

- Build PASS · Vet PASS · full Go test battery PASS · certification
  battery PASS at the final register revision.

## Boundary Note

ECOS-F:4 generates **contract-level validators**. Runtime semantic-
invariant evaluation remains out of scope (charter L55; layer-2 work is
ECOS-F:5, gated by WBS G-7 and the ADR-0140 D-5 amendment path). CP-1
proves contract realisation, not semantic execution.

---

# D-6 Opening Recommendation

## Recommendation: OPEN ECOS-F:4 WITH CHARTER AMENDMENTS

**Rationale.** The draft charter is directionally aligned with the
programme the Authority now knows it has: its mandate (realise the
derived register as executable Go artefacts through the proven
pipeline), its objective (Revision 6 → executable truth without
regressing certified posture), its non-scope list and its governance
notes all conform to the ratified planning baseline. It contains no
defect that would justify DO NOT OPEN.

It is, however, a Phase-9 successor projection that predates the
capability inventory, the dependency analysis, the ratified tranche
roadmap and the programme DECOR activation — exactly the suspicion the
commissioning direction recorded. Its gaps are those of **omission,
not contradiction**: no milestone/certification anchoring, no DECOR
reconciliation, no scale facts, no work-unit structure, no opening
gates, no FF-A guard.

**Amendment package for the opening act** (each item is a charter
amendment, not a new authority power):

| # | Amendment |
|---|---|
| 1 | Name alignment: "Domain Model Realisation" (or formally record the divergence per P-RSK-06) |
| 2 | Anchor objective and exit condition to **M-2** and **CP-1** (P-EXT-02), including the clarified M-2 reading (42 realised + FF-A verified-absent) |
| 3 | Reconcile against programme DECOR elements: P-DES-01/04/05, P-CON-01..07, P-RSK-01/05 cited in the charter body |
| 4 | Insert scale facts: 41 classes, 411 fields, 255 invariants, 14/23 typed references, enumeration postures incl. F-F open surface |
| 5 | Insert revision-envelope requirement (revisions 1..6 conformant; out-of-envelope rejected) |
| 6 | Insert FF-A no-code guard (CCR-STAGE-40 never generates) |
| 7 | Operationalise SD-1 as a mandatory CP-1 obligation (P-CON-05) |
| 8 | Adopt the D-3 work-unit decomposition (ECOS-F:4:0..4:6 family-cohort structure) |
| 9 | Insert opening-gate preconditions: OG-1..OG-4 dispositions recorded at opening (recommendations staged in D-4) |
| 10 | Adopt the D-5 CP-1 certification plan as the tranche's acceptance boundary |
| 11 | Record charter classification (planning baseline references, pause interactions, certification expectations) for the HIGH-complexity tranche |
| 12 | Add the ratified planning baseline (P-01 D-5/D-6) and programme DECOR to the charter's input list |

## Residual Risks Carried Into Opening (if approved)

| Risk | Posture |
|---|---|
| P-RSK-01 (multi-class generation volume) | Mitigated by 4:0 hardening front unit + seven-batch distribution |
| P-RSK-05 (byte-stability unproven at scale) | Discharged only at CP-1 (C-2); must not be assumed mid-tranche |
| P-RSK-02 (late gate discharge) | Mitigated by disposing OG-1/OG-2 at opening per D-4 |
| M-2 phrasing ambiguity | Resolved by amendment 2; unresolved, it becomes an acceptance-boundary dispute at closure |

---

# Acceptance Criteria Disposition

| AC | Requirement | Disposition |
|---|---|---|
| AC-1 | Active programme DECOR baseline used as comparison authority | SATISFIED — `.fugue/state/ecos/programme-decor.md` used throughout (D-1, D-2, D-4, D-6) |
| AC-2 | Every ECOS-F:4 objective mapped to programme milestone, design element, acceptance boundary | SATISFIED — mapping table below |
| AC-3 | All opening obligations (G-1, G-2, TA-R3) staged for authority review | SATISFIED — OG-1..OG-4 staged as recommendations only; none executed |
| AC-4 | Proposed work-unit structure explicitly addresses ECOS-F:4 scale risk | SATISFIED — D-3 evidence items 3-4; P-RSK-01/05 mitigation in D-6 |
| AC-5 | Final opening recommendation issued | SATISFIED — D-6: OPEN ECOS-F:4 WITH CHARTER AMENDMENTS |

## AC-2 Objective Mapping

| ECOS-F:4 Objective | Programme Milestone | Programme Design Element | Acceptance Boundary |
|---|---|---|---|
| Realise the 41 derived classes as executable artefacts (charter mandate) | M-2 (clarified: 42 + FF-A verified-absent) | P-DES-01, P-DES-04, P-DES-05 | CP-1 (C-1..C-7); closing repository-truth inspection |
| Preserve certified persistence/equivalence/restart posture (charter objective) | M-2 certification point | P-DES-03; P-CON-05 | CP-1 (C-5, C-6, C-7) |
| Hold gates PASS per revision advance (charter scope) | M-2 | P-DES-03; P-RSK-05 | CP-1 (C-2, C-3) |
| Extended repository surfaces (charter non-scope) | M-11 (ECOS-F:11) | P-EXT-03; P-CON-01 | ECOS-F:11 charter; pause lifts |
| Runtime semantic-invariant evaluation (charter non-scope) | M-3 (ECOS-F:5) | P-DES-02 | WBS G-7; ADR-0140 D-5 amendment |
| Platform binary (charter non-scope) | M-8 (ECOS-F:10) | P-DES-02 | ECOS-F:10 charter |
| IC-1 non-reintroduction (charter governance note) | — (standing) | P-CON-06 | IC-1 DISCHARGED — permanent |
| Serial commissioning (charter governance note) | — (standing) | P-CON-02 | one authority act per work unit |

---

# Boundary Statement

This review is **read-only analytical work**. It has:

- NOT modified the draft charter, any Tranche-3 record, the programme
  DECOR baseline, the register, the lattice codebase, or any protected
  area (`docs/adr/`, `docs/design/`, `docs/architecture/`);
- NOT executed any gate disposition (OG-1..OG-4 are staged
  recommendations reserved to the opening authority act);
- NOT opened, approved or commissioned ECOS-F:4 or any work unit.

Programme state is unchanged by this submission: **ECOS-F OPEN ·
INTER-TRANCHE; ECOS-F:4 NOT APPROVED; ECOS-F:4 NOT OPENED.**

# End Of Review
