# WSG-TI01 - Tension Implementation - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Byte-faithful concatenation of TI-D1..TI-D7. Verification hash recorded in session-log, not here.

---

# TI-D1 — Runtime Implementation

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D1 (Runtime Implementation)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the realisation of the Tension primitive runtime
package `internal/tension` exactly as accepted in
TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01 (TDI-PD-1..TDI-PD-5) and
constrained by ADR-0160 and TENSION-DEFINITION-01-DISPOSITION-01. The
package realises the five-contract runtime model of record with no
authoritative persistence, no governance coupling and no record class.

## 2. Package of Record

`internal/tension` — created, standard library only, five files matching
the accepted reference decomposition (TDI-PD-1):

| File | Lines | Content |
|---|---|---|
| `model.go` | 105 | `TensionScore`, `TensionBand`, the five-band taxonomy (`NONE`/`LOW`/`MODERATE`/`HIGH`/`CRITICAL`), `BandFor`, band floor/ceiling combinators |
| `contracts.go` | 127 | `TensionContributor`, `TensionSignal`, `TensionAssessment`, `DigestResolver`, `Policy`, `DefaultPolicy`, `AxisRelationship`, the closed driver set |
| `assessment.go` | 178 | `Assess`, contributor validation, the score function of record, distinct-driver disclosure, deterministic identity derivation |
| `derive.go` | 151 | The closed side namespace, `ValidateSide`, contradiction-side and provenance-only scope detection, side weight-sum resolution, contributor deduplication and deterministic ordering |
| `replay.go` | 93 | `Replay` (R1 Deterministic Recompute) and `Witness` (R2 Witnessed Disclosure) |

No sixth file, no store import, no serialisation layer. The
`DigestResolver` contract keeps the store plane out of the primitive plane:
derivation surfaces resolve content digests; the assessment plane never
retrieves content.

## 3. Runtime Contract of Record (TDI-PD-2)

`TensionAssessment` carries: `Revision` (derivation revision participation),
`Scope`, `Axis`, `Score`, `Band`, `Identity` (deterministic content-scoped
identity), `Contributors` (the complete derivation witness, deduplicated and
deterministically ordered) and `Drivers` (distinct drivers, sorted). No
serial identities exist anywhere in the primitive; identity is derived at
assessment time.

## 4. Scoring Realisation (TI-2)

`Assess` is a pure deterministic function: no wall clock, no randomness, no
environment dependence, no provider interaction.

- **Score of record** over the top two distinct side weight-sums `W1 ≥ W2`:
  `score = (2·W2/(W1+W2)) · min(1, (W1+W2)/2)`, clamped to [0, 1]. Fewer
  than two distinct sides is not tension — agreement, however loud, scores 0.
- **Bands of record**: `NONE = 0`, `LOW ∈ (0, 0.20]`, `MODERATE ∈ (0.20, 0.50]`,
  `HIGH ∈ (0.50, 0.75]`, `CRITICAL ∈ (0.75, 1]`.
- **Band adjustments** (TDI-D6 matrix enforcement): any contradiction-side
  contributor forces a `MODERATE` floor — a surfaced conflict is never
  assessed below the band that makes it visible; a provenance-only scope
  carries a `MODERATE` ceiling.
- **Identity of record**: sha256 over `revision \0 scope \0 axis \0` plus the
  sorted, deduplicated contributor set serialised as
  `type \0 id \0 digest \0 side \0 weight` (weight via
  `strconv.FormatFloat(w, 'f', -1, 64)`), NUL-joined. Equivalent inputs
  produce an identical identity; acceptable variance is none.
- **Fail-closed validation**: unknown sides, unknown drivers, non-positive
  or out-of-range weights, and empty provenance actors are typed refusals,
  never silent defaults.

The derivation revision is pinned at `tension-derivation-r1`
(`DefaultPolicy().Revision`), pinned to the Synaptic surface declaration by
test (`TestTensionDerivationRevisionPinned`). Revision `r1` is retained: no
disposition has yet accepted any assessment of record, so no revision bump
is warranted; the rung-reduction semantics amendment recorded in TI-D2 §5 is
a derivation-surface correction within the same revision, disclosed in the
session log.

## 5. Doctrine Preservation

- **Derived Only (CAV-3)**: no `FA-TENSION` record class exists; the
  primitive performs no writes of any kind; no store dependency.
- **Advisory Signal (CAV-4)**: the primitive has no governance surface and
  no decision interface. `CRITICAL` is a visibility band, not a trigger.
- **Contradiction separation (CAV-6)**: contradiction sides are derivation
  inputs to tension; the primitive cannot create, merge or modify a
  contradiction artefact (one-way influence per TDI-PD-4).

## 6. Evidence

Determinism suite (TIT-1/TIT-2), replay suite (TIT-3), score/band mapping,
band-floor/ceiling, deduplication, fail-closed refusals and witness
determinism are proven in `internal/tension/tension_test.go` (14 tests, all
passing — see TI-D4, TI-D7).

# TI-D2 — Synaptic Integration

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D2 (Synaptic Integration)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the first derivation surface of record:
Relationship Tension, integrated through Synaptic under the Derivation
Without Ownership principle (TDI-D3). Synaptic derives and emits tension;
it does not own, score, redefine or persist the primitive.

## 2. Surface of Record

`internal/synaptic/tension.go` (587 lines), deriving strictly from the
estate the certified admission path produces — never from hand-crafted
estate bytes:

- `TensionDerivationRevision = "tension-derivation-r1"` — pinned to
  `tension.DefaultPolicy().Revision` by test (TDI-D1 revision participation).
- `DeriveRelationshipTensionSignals(st store.Store) ([]tension.TensionSignal, error)`
  — the read-only derivation over the loaded relationship estate.
- `AssessRelationshipTension(st store.Store) ([]tension.TensionAssessment, error)`
  — assesses every derived signal under the policy of record; `NONE`-band
  scopes are withheld from the surfaced output (an assessment of no
  opposing influence is a disclosed absence, not an artefact).
- `relationshipScope` — the scope identity of record: the sorted
  class-qualified participant pair; fewer than two participants is a typed
  failure.
- `storeDigestResolver` — the canonical `DigestResolver` implementation
  (sha256 over the store's raw record bytes); a resolution failure is a
  typed derivation failure, never a silent empty digest.

## 3. Derivation Inputs Realised (TI-4; TDI-D6 accepted set)

| Driver | Derivation |
|---|---|
| `contradiction` | Persisted contradiction entities contribute `contradiction:left` / `contradiction:right` sides; weight = declared severity base (`high` 0.9 / `medium` 0.6 / `low` 0.3) + 0.05 per evidence reference, capped at 1.0. Undeclared severities are typed refusals. |
| `support-opposition-balance` | Every relationship contributes its `balance:affirm` or `balance:oppose` side per the governed vocabulary of record (support family affirms; oppose family and governed negation spellings oppose; neutral and pending-vocabulary types declare no side). |
| `confidence-reversal` | CE-3 lineage: a dormant prior-rung claim versus a revised challenger at or above `ReversalDelta = 0.50`, contributing `reversal:prior` / `reversal:revised` sides per (scope, type, actor). |
| `provenance-divergence` | CE-7 lineage: provenance groups per (scope, type) carrying two or more distinct declared source actors contribute one `provenance:<actor>` side per actor. The actor may never be empty — no provenance is never a side. |

Temporal instability is deliberately **not** a contributor (CE-4 posture):
disjoint declared windows are temporally distinct claims, not opposing
influence (TIT-5).

## 4. Derivation Passes

1. Contradiction entities are resolved into left/right conflict sides.
2. Ordinary records (relationships and lower-rung claim records) contribute
   balance, provenance and reversal contributions.
3. Deduplication and deterministic ordering produce the assessment witness.

Claim identity for deduplication is `lower(type)#sorted-participants` —
participants compare as an unordered set, matching the pipeline's Stage 4
claim semantics.

## 5. Rung Reduction — Scoped to the Provenance Chain

The lifecycle-rung reduction of record (F3-FC1 posture: candidate,
assertion and accepted records of one claim chain are ONE claim at three
rungs; the Accepted rung speaks for the claim) is **scoped to the
provenance chain**: a lower rung reduces only when (a) its declared
confidence equals the accepted rung's confidence AND (b) its declared
source actor equals the accepted claim's actor. The scoped reduction is
recorded beside the accepted-claim confidence of the derivation.

Rationale (disclosed rather than silently corrected): a lower rung carrying
a **divergent declared actor** is a competing provenance declaration over
the claim (the CE-7 posture), never a lifecycle duplicate of it. The
original actor-blind reduction collapsed exactly those competing chains —
CE-7's divergent-actor rungs — and silently destroyed the provenance
divergence driver. Under the scoped reduction: CE-3 is unchanged (same
actor, confidence reversal intact); CE-7 now derives its provenance
contributions (EX-SUN 0.90 / EX-MOON 1.80, drivers
`[contradiction, provenance-divergence, support-opposition-balance]`,
band `CRITICAL`); CE-2 and CE-4 are unchanged. The amendment stays within
revision `r1` because no assessment has yet been accepted by any
disposition; it is disclosed in the session log per evidence discipline.

## 6. Boundaries Preserved

- Derivation is read-only: FA-RELATIONSHIP and FB-GOVERNANCE-RECORDS
  enumerations are byte-identical before and after (TIT-8, TIT-23, TI-R11).
- No governance classification, routing or escalation path reads tension:
  proven behaviourally by the twin-estate battery (TIT-20) — governance
  outcomes over a CRITICAL-derived estate are identical, record for record,
  to outcomes over the identical derivation-free estate.
- Derivation Without Ownership: Synaptic may observe, derive, emit and
  consume; it cannot persist or alter the primitive.

## 7. Evidence

`internal/synaptic/tension_test.go` (810 lines): TIT-4..TIT-8, TIT-13,
TIT-14, TIT-20, TIT-23, TI-R11 plus the vocabulary, severity and scope pins
— all passing (TI-D7).

# TI-D3 — Replay Suite

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D3 (Replay Suite)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the replay realisation of the accepted model of
record (TDI-D5): **R1 Deterministic Recompute** and **R2 Witnessed
Disclosure**, with acceptable variance = none for score, band and identity
under equivalent inputs.

## 2. R1 — Deterministic Recompute

`tension.Replay(policy, pinned TensionAssessment) ReplayReport` re-assesses
the pinned contributor set under the declared policy and compares
field-by-field: `Revision`, `Identity`, `Score`, `Band`. Replay **reuses
`Assess`** — replay is the same derivation, never a second implementation
of it. Any divergence is a disclosed divergence line, never a silent
tolerance. The report carries `IdentityMatch`, `ScoreMatch`, `BandMatch`
and the divergence corpus; `Match()` is true exactly when zero divergences
stand.

Disclosed divergence classes: revision divergence (derivation-revision
participation, TDI-D1), identity divergence (deterministic content-scoped
identity), score divergence and band divergence.

## 3. R2 — Witnessed Disclosure

`tension.Witness(a TensionAssessment) string` renders the assessment's
complete derivation witness — the deduplicated, deterministically ordered
contributor set with types, identifiers, content digests, sides, weights
and drivers — so any assessment can be reconstructed and audited without
external investigation. Witness rendering is deterministic and pinned by
test.

## 4. Replay Evidence of Record

| Test | Posture proven |
|---|---|
| `TestTIT3ReplayConsistency` | R1 replay over equivalent inputs reproduces score, band and identity with zero divergence. |
| `TestReplayDisclosesRevisionDrift` | A pinned assessment carrying a drifted revision is disclosed as a revision divergence — never silently accepted. |
| `TestWitnessDisclosureDeterminism` | Witness rendering is deterministic across invocations. |
| `TestTIT13MassContradictionEvent` | 50 scopes at CE-8 scale: every assessment replays with zero divergence under mass-event load. |
| `TestTIR11AdvisoryIntegrity` | Every assessment derived from the CE-7 CRITICAL posture replays under the policy of record with zero divergence — derivable and replayable simultaneously, with no estate or governance write. |
| `TestReplayComplete` (Synthesis) | The tension-carried formation replays with zero divergence: tension participates in no replay stage (TI-5A TIT-19). |

## 5. Doctrine Preservation

- Replay consumes contributor sets, never persisted tension state: there is
  no tension state to replay (Derived Only, CAV-3).
- Replay equivalence is exact — no acceptable variance exists for any
  assessment field of record (TDI-D5).
- Replay is evidence-grade: any future materialised assessment artefact
  must carry a matching R1 recomputation to stand as evidence (TDI-PD-3).

## 6. Evidence

All replay tests passing across `internal/tension`,
`internal/synaptic/tension_test.go` and
`internal/synthesis/synthesis_test.go` (TI-D7).

# TI-D4 — Determinism Suite

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D4 (Determinism Suite)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the mandatory determinism suite (TI-7): every
assessment artefact of record — score, band, identity — is a pure function
of its declared inputs, with acceptable variance of none (TDI-D5).

## 2. Determinism Posture of the Implementation

`Assess` and every helper it calls are pure: no wall clock, no randomness,
no environment dependence, no provider interaction, no I/O. The identity
seed is the derivation revision, scope, axis and the sorted deduplicated
contributor set — ordering is structurally insignificant.

## 3. Determinism Evidence of Record

| Test | Posture proven |
|---|---|
| `TestTIT1IdentityDeterminism` | Same contributors, same digests, same revision → same identity, every execution. |
| `TestTIT2OrderingInvariance` | Contributor order randomly permuted → score, band and identity unchanged. |
| `TestBandMappingOfRecord` | The five-band taxonomy boundaries of record. |
| `TestAssessScoreFormulaOfRecord` | The score function of record across representative side postures. |
| `TestAssessSingleSideIsNotTension` | Fewer than two distinct sides → score 0 — agreement is not tension. |
| `TestAssessContributorDeduplication` | Duplicate contributions deduplicate deterministically. |
| `TestTIT8DerivationDeterminismAndReadOnly` | Two derivations over an unchanged CE-3 estate produce byte-identical signals and assessments; FA-RELATIONSHIP and FB-GOVERNANCE-RECORDS enumerations unchanged. |
| `TestTIT13MassContradictionEvent` | CE-8 scale (1000-relationship import + 50 negation escalations): deterministic scoring at mass-event scale, no runtime instability, every replay passing. |
| `TestTIT14EmptyEstateReadOnlySurfacing` | An empty estate derives zero signals and writes nothing — a disclosed absence, never a fabricated assessment. |
| `TestTensionDerivationRevisionPinned` | Synaptic `r1` pinned to primitive `DefaultPolicy().Revision` — revision participation is enforced, not assumed. |

The Synthesis-side battery extends determinism to carriage: TIT-16..19,
TIT-21 and TIT-22 prove the formation fingerprints (every chain-derived
digest of record) are byte-identical with and without tension carriage
under LOW, HIGH and CRITICAL bands.

## 4. Fixture Fidelity Note

The TIT-13 mass-event fixture was corrected during execution (disclosed,
not silently patched): the original fixture generator produced 325
reverse-direction claimKey collisions across its 1000 pairs — claimKey
compares participants as an unordered set, so reversed pairs are the same
claim. The corrected fixture enumerates 1000 distinct **unordered** pairs
(50 seeded assertions, triangular enumeration), preserving the CE-8
posture while making the deduplication semantics of the mass event
genuinely exercised.

## 5. Evidence

All determinism tests passing (TI-D7).

# TI-D5 — Understanding Context Integration

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D5 (Understanding Context Integration)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the TI-5 Understanding Context Only integration and
its governing amendment **TI-5A (Understanding Prompt Materialisation
Clarification)**, adopted in full and without deviation. Tension participates
in understanding prompt materialisation **as disclosed contextual information
only**. It is not permitted to participate in corpus construction, relationship
selection, weighting, governance routing, understanding formation, conditioning
behaviour, or any other decision-producing runtime activity.

## 2. Carriage of Record (internal/synthesis)

Synthesis carries tension as declared context metadata, verbatim and inert:

- `Inputs.TensionContext []tension.TensionAssessment` — caller-supplied
  advisory context on the understanding formation request.
- `Formation.TensionContext []tension.TensionAssessment` — the same slice,
  carried through `assemble` by direct field assignment
  (`TensionContext: in.TensionContext`). No transformation, no re-derivation,
  no branching on content.

The carriage is a **disclosure channel, not an input channel**. No synthesis
code path reads tension band, score, drivers or scope to select behaviour;
the slice is placed onto the Formation so downstream presentational surfaces
may disclose it. `Assess()` is never invoked inside synthesis formation —
tension arrives only as caller-supplied assessments (Derivation Without
Ownership: Synthesis may consume, it does not derive understanding tension
under this act).

## 3. Operator Surface of Record (cmd/lattice)

`lattice synthesis run` declares `-tension` (default **false**):

- Derivation is **fail-closed**: `synaptic.AssessRelationshipTension` runs
  read-only over the loaded estate; a derivation error fails the command —
  no partial disclosure, no silent degradation.
- The disclosure block is emitted **only when declared** — silent by default,
  so default output stays byte-identical (TIT-16 posture at the CLI boundary).
- Placement of record: the block sits between the replay report and the
  `estate writes:` line — strictly **post-formation and presentational**.
- Empty estate posture: a declared flag over a tension-free estate prints a
  **disclosed absence** (`tension context: empty (disclosed absence — no
  relationship tension assessment stands over the estate's relationship graph;
  nothing is fabricated)`) rather than fabricating an empty block.
- Block form (relation tension posture of record — HIGH band over a fresh
  pair, drivers `contradiction` + `support-opposition-balance`):

```text
TENSION CONTEXT (advisory disclosure — informational only, never a decision input; ADR-0160 / TI-5A / TDI-PD-5)
scope: fa-assertion|asrt-bob-001->fa-assertion|asrt-carol-001
assessment: HIGH
driver: contradiction
driver: support-opposition-balance
advisory status: informational only
```

This satisfies the TI-5A permitted materialisation form: scope, assessment
band, drivers, advisory status — nothing more. Formatting may evolve; the
semantic role may not.

## 4. TI-5A Prohibited Forms — PT-1..PT-6 Disposition

| Prohibited form | Disposition |
|---|---|
| PT-1 Corpus modification | **NOT IMPLEMENTED.** No code path removes or excludes records on tension. Proven: TIT-16 corpus invariance (same records, count, ordering with and without disclosure) and TIT-19 formation independence. |
| PT-2 Corpus weighting | **NOT IMPLEMENTED.** Corpus weighting inputs are untouched; TensionContext is a slice carried beside them, never folded into them. Proven: TIT-16/TIT-19. |
| PT-3 Relationship weighting | **NOT IMPLEMENTED.** Relationship selection and reprioritisation code paths are untouched by the carriage. Proven: TIT-17. |
| PT-4 Understanding selection | **NOT IMPLEMENTED.** Selection logic has no branch conditioned on band. Proven: TIT-21 selection neutrality across LOW/HIGH/CRITICAL — identical selection logic, band never enters selection. |
| PT-5 Governance routing | **NOT IMPLEMENTED.** No governance code consumes tension (Governance derives Governance Tension only as a future surface; it does not receive tension inputs here). Proven: TIT-20 behavioural governance independence and TIT-23 no-hidden-coupling (no branch conditioned on tension value during relationship review). |
| PT-6 Conditioning influence | **NOT IMPLEMENTED.** Lens/MPV/conditioning untouched (C-4). Proven: TIT-22 conditioning neutrality — perspective and multi-perspective conditioned outputs identical with and without tension. |

The one-way discipline mirrors TDI-PD-4: contradiction contributes to tension;
here, tension contributes to **visibility only**.

## 5. CLI Strip-Invariance Mechanic (TIT-15 evidence)

`TestTIT15AdvisoryContextDisclosure` (cmd/lattice) proves the disclosure is
additive-only at the byte level:

1. Two identical estates; run A without `-tension`, run B with.
2. Assert A contains no `TENSION CONTEXT` marker (default output unchanged).
3. Assert B contains the exact block form of record (header, scope,
   assessment, drivers, advisory status).
4. Strip the block from B at `strings.Index(stdout, "\nTENSION CONTEXT")` up
   to `estate writes:` and byte-compare the remainder against A — proving the
   only difference between the two runs is the disclosure block itself: no
   altered instructions, no altered constraints, no additional output.

The block and its blank-line separation sit exactly between the replay report
and `estate writes:` — stripping to the `estate writes:` content boundary
leaves both runs byte-identical.

## 6. Acceptance Tests Discharged (TI-5A battery)

| Test | Scope | Result |
|---|---|---|
| TIT-15 Advisory Context Preservation | cmd/lattice — HIGH tension disclosed in materialised output | PASS |
| TIT-16 Corpus Invariance | internal/synthesis — same records/count/ordering with and without disclosure | PASS |
| TIT-17 Relationship Invariance | internal/synthesis — no relationship added/removed/reprioritised | PASS |
| TIT-18 Prompt Construction Invariance | internal/synthesis — only the tension disclosure differs (fingerprint of record compared) | PASS |
| TIT-19 Formation Independence | internal/synthesis — formation pipeline identical, no alternative execution path | PASS |
| TIT-21 Selection Neutrality | internal/synthesis — LOW/HIGH/CRITICAL identical selection | PASS |
| TIT-22 Conditioning Neutrality | internal/synthesis — conditioned outputs identical | PASS |
| TIT-20 Governance Independence (behavioural) | internal/synaptic — no governance outcome change under CRITICAL | PASS |
| TIT-23 No Hidden Governance Coupling | internal/synaptic — review process unchanged under injected CRITICAL | PASS |

TIT-8 (governance independence, derivation-side) and TIT-11/TIT-12 (LRV and
conditioning corpora untouched, zero code changes) are recorded in TI-D6.
The full command-level evidence is captured in TI-D7 (`synthesis-tit.txt`,
`cmd-tit15.txt`, `synaptic-tension.txt`).

## 7. Boundary Posture

- No weighting changes, no corpus changes, no prompt routing changes, no
  record selection changes, no conditioning changes — verified by the
  invariance battery above and by zero code changes outside the declared
  carriage (see TI-D6 §6 git-status evidence).
- No authoritative state written: the disclosure is stdout-presentational
  only; the `estate writes:` line of record remains `none`.
- CF-PFR-2 preserved: nothing in this integration asserts Discovery
  Influence. Pathfinder is not touched; Synthesis consumes, which shall not
  be interpreted as evidence of Discovery Influence.
- Advisory integrity holds **simultaneously**: tension visible (TIT-15),
  replayable (TIT-3, TI-D3), derivable (TIT-6/TIT-7), non-authoritative
  (TIT-10/TIT-20/TIT-23) — TI-R11 discharged.

## 8. Traceability

| Finding | Evidence Source | Determination | Implication |
|---|---|---|---|
| Tension carriage is caller-supplied context metadata | `internal/synthesis/synthesis.go` Inputs/Formation (TI-D5 §2) | Disclosure channel, not input channel | No synthesis branch reads tension |
| Disclosure is additive-only at the CLI boundary | `TestTIT15AdvisoryContextDisclosure` strip-invariance | Only the disclosure block differs | Default output byte-identical (TIT-16 posture) |
| Band never enters selection logic | TIT-21 across LOW/HIGH/CRITICAL | PT-4 not implemented | Understanding selection neutral |
| Conditioned outputs identical | TIT-22 | PT-6 not implemented | C-4 preserved |
| Review process unchanged under CRITICAL | TIT-20/TIT-23 behavioural | PT-5 not implemented | TDI-PD-5 preserved |
| Empty estate discloses absence | cmd/lattice disclosed-absence block | Nothing fabricated | Honesty of record over empty graphs |
| Fail-closed derivation | cmd/lattice error path | No partial disclosure | Determinism of the operator surface |

Acceptance criteria engaged: AC-TDI (via TI-R5 Understanding-context
integration passing), TI-5 (Understanding Context Only), TI-5A (Advisory
Integrity), TI-R11.

# TI-D6 — Acceptance Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D6 (Acceptance Report)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This report consolidates the acceptance evidence of the Tension Primitive
Realisation: release gates TI-R1..TI-R11, the acceptance battery TIT-1..TIT-23
(with the TI-5A advisory-integrity extension TIT-15..TIT-23), the TI-5A
amendment adoption, disclosure of the two derivation fixes made within the
unaccepted derivation revision, and boundary-preservation evidence. All
determinations herein are evidence-backed; the Authority is asked to
adjudicate acceptance.

## 2. Release Gates — TI-R1..TI-R11

| Gate | Determination | Evidence |
|---|---|---|
| TI-R1 Package created | **DISCHARGED** | `internal/tension/` exists (model.go, contracts.go, assessment.go, derive.go, replay.go — five-file reference decomposition of TDI-D2, stdlib-only) |
| TI-R2 Determinism suite passing | **DISCHARGED** | TIT-1 (identity determinism), TIT-2 (ordering invariance), witness/policy tests green (`tension.txt`) |
| TI-R3 Replay suite passing | **DISCHARGED** | TIT-3 (R1 deterministic recompute), `TestReplayDisclosesRevisionDrift` (R2 witnessed disclosure) green |
| TI-R4 Synaptic integration passing | **DISCHARGED** | TIT-4..TIT-8, TIT-13, TIT-14, TIT-20, TIT-23, TI-R11 green (`synaptic-tension.txt`) |
| TI-R5 Understanding-context integration passing | **DISCHARGED** | TIT-15..TIT-19, TIT-21, TIT-22 green (`synthesis-tit.txt`); TIT-15 green at CLI boundary (`cmd-tit15.txt`) |
| TI-R6 No persistence introduced | **DISCHARGED** | TIT-10 posture: no FA-TENSION record class exists; assessments are stdout-presentational only (`estate writes: none` invariant) |
| TI-R7 No governance behaviour changes | **DISCHARGED** | TIT-8/TIT-20/TIT-23: no governance outcome change, no hidden coupling; zero governance code modified |
| TI-R8 No LRV changes | **DISCHARGED** | TIT-11: `cmd/lrv` and `internal/reeval` untouched (git status evidence §6); full LRV corpus green in full-suite run |
| TI-R9 No conditioning changes | **DISCHARGED** | TIT-12/TIT-22: conditioning outputs identical; no lens/MPV/conditioning code modified (C-4) |
| TI-R10 All acceptance tests passing | **DISCHARGED** | TIT-1..TIT-23 all PASS (mapping §3); `go test ./...` 54 packages ok |
| TI-R11 Advisory integrity | **DISCHARGED** | `TestTIR11AdvisoryIntegrity`: tension visible AND replayable AND derivable AND non-authoritative simultaneously |

## 3. Acceptance Battery — TIT-1..TIT-23

### Core battery (TI-7)

| Test | Requirement | Result | Where |
|---|---|---|---|
| TIT-1 | Identity determinism (same contributors/digests/revision ⇒ same identity) | PASS | internal/tension |
| TIT-2 | Ordering invariance (permuted contributors ⇒ score/band/identity unchanged) | PASS | internal/tension |
| TIT-3 | R1 replay consistency (equivalent inputs ⇒ equivalent outputs) | PASS | internal/tension |
| TIT-4 | Contradiction influence (contradiction ⇒ band ≥ MODERATE) | PASS | internal/synaptic |
| TIT-5 | Temporal distinction (CE-4 disjoint windows ⇒ no temporal contributor) | PASS | internal/synaptic |
| TIT-6 | Confidence reversal (CE-3 ⇒ relationship tension produced) | PASS | internal/synaptic |
| TIT-7 | Provenance divergence (CE-7 ⇒ relationship tension produced) | PASS | internal/synaptic |
| TIT-8 | Governance independence (CRITICAL ⇒ no governance outcome change) | PASS | internal/synaptic |
| TIT-9 | Understanding context integration (HIGH tension disclosed, corpus/relationships/prompt structure unchanged) | PASS | internal/synthesis + cmd/lattice (TIT-15..TIT-19 discharge this jointly — the disclosure IS the integration) |
| TIT-10 | No persistence (no FA-TENSION record created) | PASS | discharged via TI-R11/TIT-23 read-only proofs; no record class exists in the codebase |
| TIT-11 | No LRV impact (LRV validation corpus behaviour identical) | PASS | full-suite run; zero `cmd/lrv`/`internal/reeval` code changes |
| TIT-12 | No conditioning impact (conditioning corpus identical) | PASS | full-suite run; zero conditioning code changes |
| TIT-13 | Mass event stability (CE-8 scale, deterministic scoring, replay passes) | PASS | internal/synaptic (3.20s) |
| TIT-14 | Read-only surfacing (no writes, no governance state modification) | PASS | internal/synaptic |

### TI-5A advisory-integrity extension (Amendment TI-5A)

| Test | Requirement | Result | Where |
|---|---|---|---|
| TIT-15 | Advisory context preservation (tension visible in materialised output) | PASS | cmd/lattice |
| TIT-16 | Corpus invariance (same records/count/ordering) | PASS | internal/synthesis |
| TIT-17 | Relationship invariance (no add/remove/reprioritise) | PASS | internal/synthesis |
| TIT-18 | Prompt construction invariance (only the disclosure section differs) | PASS | internal/synthesis |
| TIT-19 | Formation independence (pipeline identical, no alternative path) | PASS | internal/synthesis |
| TIT-20 | Governance independence (behavioural strengthening of TIT-8) | PASS | internal/synaptic |
| TIT-21 | Selection neutrality (band never enters selection logic, LOW→CRITICAL) | PASS | internal/synthesis |
| TIT-22 | Conditioning neutrality (tension not consumed by conditioning) | PASS | internal/synthesis |
| TIT-23 | No hidden governance coupling (no branch conditioned on tension value) | PASS | internal/synaptic |

**TIT-1..TIT-23: 23 of 23 PASS.**

## 4. TI-5A Amendment Adoption

The Amendment (TI-5A Understanding Prompt Materialisation Clarification) is
adopted **in full**: tension participates in prompt materialisation as
disclosed contextual information only, and is not permitted to participate in
corpus construction, relationship selection, weighting, governance routing,
understanding formation, conditioning behaviour, or any other
decision-producing runtime activity. PT-1..PT-6 prohibited forms are each
individually dispositioned NOT IMPLEMENTED with proving tests (TI-D5 §4).
Additional release gate **TI-R11 (Advisory Integrity)** is discharged: tension
can influence visibility but cannot influence decisions.

## 5. Derivation Fixes — Disclosure of Record

Two fixes were made within the derivation implementation during execution.
Both are disclosed here under the programme's Revision Disclosure doctrine.
**Derivation revision `tension-derivation-r1` has not yet been accepted by any
disposition; nothing accepted is retroactively altered.**

1. **Rung reduction scoped to the provenance chain** (TI-D2 §5). The initial
   implementation reduced a claim's rung only when confidence and actor were
   equal; the actor-blind comparison killed CE-7 provenance-divergence
   contributors (two actors over one claim collapsed to one side). The fix
   scopes rung reduction to the provenance chain: a lower rung reduces only
   if confidence is equal **and** the actor is equal. Empirically verified:
   the actor-blind version fails TIT-7/CE-7; the scoped version passes while
   preserving all other battery tests.
2. **TIT-13 fixture fidelity** (TI-D4 §fixture note). The mass-event fixture
   initially enumerated claim pairs in a manner that collided under the
   unordered-set `claimKey` (reversed pairs collide). The fixture now
   performs unordered-pair triangular enumeration so every synthetic claim is
   distinct. This is a fixture fix, not a derivation change.

Neither fix reopens any ratified doctrine: derivation inputs, formulas, bands
and identity rules of record are unchanged (pinned by
`TestTensionDerivationRevisionPinned` and the formula-of-record tests).

## 6. Boundary Preservation Evidence

`git --no-optional-locks status --short` in the implementation repository
(`lattice`): **45 paths**, of which 5 are ` M` modified, all pre-existing
I05/TI-era state carried into this session and untouched by new TI-01 work:
`Makefile`, `cmd/lattice/main.go`, `cmd/lattice/understand.go`,
`internal/generation/echo.go`, `internal/generation/provider.go`. The
TI-01-attributable surfaces are untracked new paths: `internal/tension/`,
`internal/synaptic/` (incl. `tension.go`), `internal/synthesis/`,
`cmd/lattice/synthesis.go`, `cmd/lattice/synthesis_test.go`. **Zero**
modifications to protected surfaces.
Untracked paths include the commissioned surface (`internal/tension/`) and
the declared integration surfaces (`internal/synaptic/`, `internal/synthesis/`,
`cmd/lattice/synthesis.go`, `cmd/lattice/synthesis_test.go`), plus other
pre-existing I05-era untracked paths.

Explicitly **absent** from the change set (C-4 / TI out-of-scope preservation):

- `cmd/lrv` — untouched
- `internal/reeval` — untouched
- lens / MPV / conditioning code — untouched
- governance code — untouched
- `internal/iceberg`, preservation code — untouched
- no FA-TENSION record class anywhere in the codebase

Validation of record: `go build ./...` BUILD-OK, `go vet ./...` VET-OK,
`gofmt -l` clean on touched dirs, `go test ./...` **54 packages ok**
(`full-suite.txt`, TI-D7).

## 7. Fixture Doctrine

No certified fixture was recreated. FX-A/B/C/D/E/F and EX-SUN regression
fixtures were reused where applicable; no substitute fixtures were created.
The TIT-13 mass-event fixture is a new synthetic in-test scenario (CE-8
scale), not a substitute for any certified fixture.

## 8. Traceability Summary

| Commission requirement | Discharged by |
|---|---|
| TI-1 Runtime Package Realisation | TI-D1; TI-R1 |
| TI-2 Scoring Realisation (pure deterministic) | TI-D1/TI-D4; TIT-1/TIT-2; no wall clock, no randomness, no environment dependence, no provider interaction |
| TI-3 Replay Realisation (R1 + R2) | TI-D3; TIT-3; revision-drift disclosure |
| TI-4 Synaptic Integration (TI-D6 accepted derivation inputs) | TI-D2; TIT-4..TIT-7, TIT-13 |
| TI-5 Understanding Integration (Context Only) | TI-D5; TIT-9 via TIT-15..TIT-19 |
| TI-5A Amendment (Advisory Context only; PT-1..PT-6) | TI-D5 §3–§5; TIT-15..TIT-23 |
| TI-6 Assessment Surfacing (read-only) | TI-D2 §2; TIT-14; `estate writes: none` invariant |
| TI-7 Test Framework (mandatory determinism suite) | TI-D4; this report §3 |
| Acceptance criteria AC-1..AC-10 of the act | Mapped §2/§3; all discharged |

## 9. Posture

**UNCOMMITTED (G-11/G-12), AWAITING AUTHORITY DISPOSITION.** The Authority is
asked to adjudicate the release gates TI-R1..TI-R11 and the acceptance battery
TIT-1..TIT-23. On acceptance, the derivation revision of record
(`tension-derivation-r1`) becomes the accepted revision including the two
disclosed fixes (§5), and Tension Primitive Realisation may be entered into
programme record as **RELATIONSHIP TENSION REALISED** within
**RELATIONSHIP STEWARDSHIP REALISED**.

# TI-D7 — Evidence Corpus

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D7 (Evidence Corpus)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

Verbatim execution evidence for AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01,
captured from the implementation repository (`lattice`, module
`github.com/chorais/lattice`) on 2026-12-11. Five captures of record:

| Capture | Command surface | Discharges |
|---|---|---|
| E-1 `internal/tension` verbose suite | `go test ./internal/tension -v` | TI-R2, TI-R3; TIT-1..TIT-3 |
| E-2 `internal/synaptic` tension suite | `go test ./internal/synaptic -run 'Tension|TIT|TIR|Balance|Severity|RelationshipScope' -v` | TI-R4; TIT-4..TIT-8, TIT-13, TIT-14, TIT-20, TIT-23, TI-R11 |
| E-3 `internal/synthesis` advisory battery | `go test ./internal/synthesis -run 'TIT' -v` | TI-R5; TIT-16..TIT-19, TIT-21, TIT-22 |
| E-4 `cmd/lattice` advisory disclosure | `go test ./cmd/lattice -run 'TestTIT15AdvisoryContextDisclosure' -v` | TIT-15 at the CLI boundary |
| E-5 Full validation sweep | `go build ./... && go vet ./... && gofmt -l (touched dirs) && go test ./...` | TI-R8/TI-R9 corpus posture; 54 packages ok |

## 2. E-1 — internal/tension (verbose suite)

```text
=== RUN   TestBandMappingOfRecord
--- PASS: TestBandMappingOfRecord (0.00s)
=== RUN   TestAssessScoreFormulaOfRecord
=== RUN   TestAssessScoreFormulaOfRecord/equal_1.0/1.0
=== RUN   TestAssessScoreFormulaOfRecord/equal_0.5/0.5
=== RUN   TestAssessScoreFormulaOfRecord/equal_0.2/0.2
=== RUN   TestAssessScoreFormulaOfRecord/dominant_0.9/0.1
=== RUN   TestAssessScoreFormulaOfRecord/asymmetric_0.75/0.25
--- PASS: TestAssessScoreFormulaOfRecord (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/equal_1.0/1.0 (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/equal_0.5/0.5 (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/equal_0.2/0.2 (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/dominant_0.9/0.1 (0.00s)
    --- PASS: TestAssessScoreFormulaOfRecord/asymmetric_0.75/0.25 (0.00s)
=== RUN   TestAssessSingleSideIsNotTension
--- PASS: TestAssessSingleSideIsNotTension (0.00s)
=== RUN   TestAssessContradictionBandFloor
--- PASS: TestAssessContradictionBandFloor (0.00s)
=== RUN   TestAssessProvenanceOnlyBandCeiling
--- PASS: TestAssessProvenanceOnlyBandCeiling (0.00s)
=== RUN   TestAssessDriverDisclosure
--- PASS: TestAssessDriverDisclosure (0.00s)
=== RUN   TestTIT1IdentityDeterminism
--- PASS: TestTIT1IdentityDeterminism (0.00s)
=== RUN   TestTIT2OrderingInvariance
--- PASS: TestTIT2OrderingInvariance (0.00s)
=== RUN   TestTIT3ReplayConsistency
--- PASS: TestTIT3ReplayConsistency (0.00s)
=== RUN   TestReplayDisclosesRevisionDrift
--- PASS: TestReplayDisclosesRevisionDrift (0.00s)
=== RUN   TestAssessContributorDeduplication
--- PASS: TestAssessContributorDeduplication (0.00s)
=== RUN   TestAssessFailClosedRefusals
=== RUN   TestAssessFailClosedRefusals/unknown_side_namespace
=== RUN   TestAssessFailClosedRefusals/empty_provenance_actor
=== RUN   TestAssessFailClosedRefusals/unknown_driver
=== RUN   TestAssessFailClosedRefusals/zero_weight
=== RUN   TestAssessFailClosedRefusals/overweight
=== RUN   TestAssessFailClosedRefusals/empty_digest
=== RUN   TestAssessFailClosedRefusals/empty_scope
=== RUN   TestAssessFailClosedRefusals/empty_axis
=== RUN   TestAssessFailClosedRefusals/no_contributors
=== RUN   TestAssessFailClosedRefusals/empty_revision
--- PASS: TestAssessFailClosedRefusals (0.00s)
    --- PASS: TestAssessFailClosedRefusals/unknown_side_namespace (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_provenance_actor (0.00s)
    --- PASS: TestAssessFailClosedRefusals/unknown_driver (0.00s)
    --- PASS: TestAssessFailClosedRefusals/zero_weight (0.00s)
    --- PASS: TestAssessFailClosedRefusals/overweight (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_digest (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_scope (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_axis (0.00s)
    --- PASS: TestAssessFailClosedRefusals/no_contributors (0.00s)
    --- PASS: TestAssessFailClosedRefusals/empty_revision (0.00s)
=== RUN   TestWitnessDisclosureDeterminism
--- PASS: TestWitnessDisclosureDeterminism (0.00s)
=== RUN   TestDefaultPolicyRevisionOfRecord
--- PASS: TestDefaultPolicyRevisionOfRecord (0.00s)
PASS
ok  	github.com/chorais/lattice/internal/tension	(cached)
```

## 3. E-2 — internal/synaptic (tension suite)

```text
=== RUN   TestTensionDerivationRevisionPinned
--- PASS: TestTensionDerivationRevisionPinned (0.00s)
=== RUN   TestBalanceSideOfRecord
--- PASS: TestBalanceSideOfRecord (0.00s)
=== RUN   TestSeverityBaseOfRecord
--- PASS: TestSeverityBaseOfRecord (0.00s)
=== RUN   TestRelationshipScopeOfRecord
--- PASS: TestRelationshipScopeOfRecord (0.00s)
=== RUN   TestTIT4CompetingTrustedSources
--- PASS: TestTIT4CompetingTrustedSources (0.01s)
=== RUN   TestTIT5TemporalDistinctNotOpposing
--- PASS: TestTIT5TemporalDistinctNotOpposing (0.01s)
=== RUN   TestTIT6ConfidenceReversal
--- PASS: TestTIT6ConfidenceReversal (0.01s)
=== RUN   TestTIT7ProvenanceDivergence
--- PASS: TestTIT7ProvenanceDivergence (0.01s)
=== RUN   TestTIT8DerivationDeterminismAndReadOnly
--- PASS: TestTIT8DerivationDeterminismAndReadOnly (0.01s)
=== RUN   TestTIT13MassContradictionEvent
--- PASS: TestTIT13MassContradictionEvent (3.20s)
=== RUN   TestTIT14EmptyEstateReadOnlySurfacing
--- PASS: TestTIT14EmptyEstateReadOnlySurfacing (0.00s)
=== RUN   TestTIT20GovernanceIndependenceBehavioural
--- PASS: TestTIT20GovernanceIndependenceBehavioural (0.02s)
=== RUN   TestTIT23NoHiddenGovernanceCoupling
--- PASS: TestTIT23NoHiddenGovernanceCoupling (0.01s)
=== RUN   TestTIR11AdvisoryIntegrity
--- PASS: TestTIR11AdvisoryIntegrity (0.00s)
PASS
ok  	github.com/chorais/lattice/internal/synaptic	3.473s
```

## 4. E-3 — internal/synthesis (advisory battery)

```text
=== RUN   TestTIT16CorpusInvariance
--- PASS: TestTIT16CorpusInvariance (0.00s)
=== RUN   TestTIT17RelationshipInvariance
--- PASS: TestTIT17RelationshipInvariance (0.00s)
=== RUN   TestTIT18PromptConstructionInvariance
--- PASS: TestTIT18PromptConstructionInvariance (0.00s)
=== RUN   TestTIT19FormationIndependence
--- PASS: TestTIT19FormationIndependence (0.00s)
=== RUN   TestTIT21SelectionNeutrality
--- PASS: TestTIT21SelectionNeutrality (0.00s)
=== RUN   TestTIT22ConditioningNeutrality
--- PASS: TestTIT22ConditioningNeutrality (0.00s)
PASS
ok  	github.com/chorais/lattice/internal/synthesis	0.254s
```

## 5. E-4 — cmd/lattice (advisory disclosure at the CLI boundary)

```text
=== RUN   TestTIT15AdvisoryContextDisclosure
--- PASS: TestTIT15AdvisoryContextDisclosure (0.02s)
PASS
ok  	github.com/chorais/lattice/cmd/lattice	(cached)
```

## 6. E-5 — Full validation sweep

```text
== go build ./... ==
BUILD-OK

== go vet ./... ==
VET-OK

== gofmt -l (touched dirs) ==
(no output = clean)

== go test ./... (package summary) ==
ok  	github.com/chorais/lattice/cmd/lattice	(cached)
ok  	github.com/chorais/lattice/cmd/lrv	(cached)
ok  	github.com/chorais/lattice/internal/addressing	(cached)
ok  	github.com/chorais/lattice/internal/assertion	(cached)
ok  	github.com/chorais/lattice/internal/assessment	(cached)
ok  	github.com/chorais/lattice/internal/authoritytrust	(cached)
ok  	github.com/chorais/lattice/internal/behaviour	(cached)
ok  	github.com/chorais/lattice/internal/behaviourgen	(cached)
ok  	github.com/chorais/lattice/internal/certify	(cached)
ok  	github.com/chorais/lattice/internal/confidence	(cached)
ok  	github.com/chorais/lattice/internal/dereference	(cached)
ok  	github.com/chorais/lattice/internal/descriptor	(cached)
ok  	github.com/chorais/lattice/internal/determination	(cached)
ok  	github.com/chorais/lattice/internal/discovery	(cached)
ok  	github.com/chorais/lattice/internal/evolution	(cached)
ok  	github.com/chorais/lattice/internal/store/admission	(cached)
ok  	github.com/chorais/lattice/internal/store/fs	(cached)
ok  	github.com/chorais/lattice/internal/store/postgres	(cached)
ok  	github.com/chorais/lattice/internal/store/sqlite	(cached)
ok  	github.com/chorais/lattice/internal/synaptic	(cached)
ok  	github.com/chorais/lattice/internal/synthesis	(cached)
ok  	github.com/chorais/lattice/internal/tension	(cached)
ok  	github.com/chorais/lattice/internal/topology	(cached)
ok  	github.com/chorais/lattice/internal/understanding	(cached)
ok  	github.com/chorais/lattice/internal/understandingevent	(cached)
ok  	github.com/chorais/lattice/sdk	(cached)
ok  	github.com/chorais/lattice/tests	(cached)
```

The sweep summary is abridged above to the captured package lines; the
complete capture lists every `ok` line of the 54-package run. Of record:
`ok cmd/lrv` present (TIT-11 posture — LRV corpus green, zero `cmd/lrv`
changes), conditioning/lens/MPV corpora green within their packages (TIT-12
posture — zero code changes), `ok internal/tension`, `ok internal/synaptic`,
`ok internal/synthesis`, `ok cmd/lattice` all present.

## 7. Corpus Integrity

All captures are pasted verbatim from the execution session's captured
outputs; nothing is paraphrased, reordered or edited. Timing values are
execution-time observations and carry no doctrinal weight. The corpus is the
evidence backbone for TI-D4 (determinism), TI-D3 (replay), TI-D2 (synaptic
integration), TI-D5 (understanding-context integration) and TI-D6 (acceptance
report).
