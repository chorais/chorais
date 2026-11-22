# ECOS-F:7:4
# D-1 Corpus Preparation Report (S-1)

## Status

Deliverable of ECOS-F:7:4 Corpus & CP-4 Preparation, commissioned under
Part II of the Combined ECOS-F:7:3 Acceptance Determination &
ECOS-F:7:4 Commissioning Authority Act (Fugue-Fast AF-2, third
instance). Tranche ECOS-F:7 Knowledge Execution & Determinations;
milestone M-5 active; certification target CP-4 active. Implementation
repository: lattice (Go). This report records the three corpus estates
built this work unit — assessment, determination and foundation — as
executable conformance evidence toward CP-4. No CP-4 certification
execution occurred (E-1). All thirteen standing pauses remain unlifted.

## Corpus Design Principles

Every estate was built under the same discipline:

```text
expectations-as-data     fixture expectations are declarative records
                         executed against the real production executors;
                         no dead or test-only execution paths exist
strict zero-delta        the assess surface is read-only; a strict
invariants               zero-delta population invariant is asserted on
                         every record class for every fixture — no
                         fixture execution may advance, mutate or add
                         any record
verbatim denial          denial expectations assert the exact denial
reasons                  reason sentences emitted by the executor, not
                         substrings or prefixes
exact class-count        candidate_delta and governance_delta
deltas                   expectations assert exact class-count deltas,
                         never inequalities or minimums
calibrated, never        fixtures were calibrated against actual
weakened                 executor output (governance_proposals counts,
                         semantic observation tallies, verbatim denial
                         sentences) — never weakened to pass
```

## Estate Inventory — Assessment Corpus

Location `tests/fixtures/assessment/`: index + 14 fixtures + `seeds/`
(7 seeds). Runner `internal/assessment/corpus_test.go`.

```text
ID                                       Coverage     Note
ass-positive-evolution                   positive     governance_proposals = 2,
                                                      including a B-7 ACCESS
                                                      evaluation
ass-positive-maturity                    positive
ass-positive-dissonance                  positive     governance_proposals = 0
ass-positive-quiet-evolution             quiet        governance_proposals = 1
ass-boundary-maturity-assertion          boundary     maturity assessment on an
                                                      assertion → denied ET-1
                                                      E-REF-TYPING
ass-denial-subject-not-realised          denial
ass-denial-visibility-denied             denial       FA-ASSERTION is
                                                      visibility-gated
ass-neg-duplicate-key                    negative
ass-neg-empty                            negative
ass-neg-missing-id                       negative
ass-neg-root-scalar                      negative
ass-neg-unknown-assessment               negative
ass-neg-unknown-field                    negative
ass-neg-unparseable                      negative
```

Runner tests: `TestAssessmentCorpusEstateIntegrity`,
`TestAssessmentCorpusConformance`,
`TestAssessmentCorpusProviderConformance` (sqlite + postgres legs).
The strict zero-delta population invariant is asserted on every record
class for every fixture — the assess surface writes nothing, ever.

## Estate Inventory — Determination Corpus

Location `tests/fixtures/determination/`: index + 15 fixtures +
`seeds/` (5 seeds, including a hand-crafted FF-EVOLUTION-CANDIDATE
seed). Runner `internal/determination/corpus_test.go`. Fixtures
declare an executor key (`propose` | `determine`).

```text
ID                                       Coverage     Note
det-positive-assertion-promotion         positive
det-positive-relationship-promotion      positive
det-positive-determination               positive     determination over the
                                                      crafted candidate
det-denial-subject-not-realised          denial
det-denial-proposal-not-realised         denial
det-boundary-record-identity-collision   boundary     ET-1 at the store
                                                      identity level, op
                                                      persist, empty rule —
                                                      re-execution of a
                                                      persisted determination
                                                      record
det-neg-duplicate-key                    negative
det-neg-empty                            negative
det-neg-missing-id                       negative
det-neg-root-scalar                      negative
det-neg-unknown-field                    negative
det-neg-unparseable                      negative
det-neg-evidence-subject-mismatch        negative     → E-EVIDENCE-SUBJECT-
                                                      MISMATCH
det-neg-ladder-violation                 negative     → E-ENUM-MEMBERSHIP
                                                      (ladder)
det-neg-unknown-outcome                  negative     → E-ENUM-MEMBERSHIP
                                                      (outcome)
```

Runner tests: `EstateIntegrity`, `Conformance`,
`ProviderConformance` (sqlite + postgres legs). Expectations assert
exact `candidate_delta` / `governance_delta` class-count deltas and
verbatim denial reasons.

## Estate Inventory — Foundation Corpus

Location `tests/fixtures/foundation/`: index + 13 fixtures + `seeds/`
(10 seeds). Runner `internal/evolution/corpus_test.go`, which wraps
each fixture request body under a `request:` root envelope
(`raw_request` carries the full payload).

```text
ID                                       Coverage     Note
fnd-positive-assertion                   positive     linkage 2
fnd-positive-relationship                positive     linkage 0
fnd-denial-candidate-not-realised        denial
fnd-denial-visibility-denied             denial
fnd-neg-unknown-trigger                  negative     → E-ENUM-MEMBERSHIP
                                                      (trigger)
fnd-neg-wrong-candidate-class            negative     → E-REF-TYPING
fnd-neg-duplicate-key                    structural negative
fnd-neg-empty                            structural negative
fnd-neg-missing-id                       structural negative
fnd-neg-record-missing-key               structural negative
fnd-neg-root-scalar                      structural negative
fnd-neg-unknown-field                    structural negative
fnd-neg-unparseable                      structural negative
```

Runner tests: `EstateIntegrity`, `Conformance`,
`ProviderConformance`, and runner-level
`TestFoundationCorpusReExecutionCollision` — the re-execution
collision boundary is asserted at runner level per the fixture-format
fallback clause. Expectations assert exact
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS class-count deltas.

## Coverage Classification

```text
estate        positives  quiet  boundary  denials  negatives  total
assessment            4      1         1        2          7      14
determination         3      0         1        2          9      15
foundation            2      0         0        2          9      13
total                 9      1         2        6         25      42
```

Every estate carries positive, quiet (where the surface admits one),
boundary, denial and negative coverage. No estate relies on a single
happy path.

## Seeds

Each estate carries a `seeds/` directory with pre-persisted records
that establish the store population a fixture requires before its
request executes:

```text
assessment     7 seeds   pre-persisted store populations for the
                         positive/quiet fixtures (subject and evidence
                         records the assessor enumerates)
determination  5 seeds   including a hand-crafted
                         FF-EVOLUTION-CANDIDATE seed — the subject of
                         det-positive-determination
foundation    10 seeds   candidate, subject, evidence and governance
                         populations consumed by the foundation
                         executor (linkage-2 and linkage-0 positives)
```

Seeds are persisted through the production persist path; no fixture
constructs store state through any side channel.

## Runner Description

Three corpus runners, ten new tests in total:

```text
internal/assessment/corpus_test.go     3 tests  integrity, conformance,
                                                provider conformance
internal/determination/corpus_test.go  3 tests  integrity, conformance,
                                                provider conformance
internal/evolution/corpus_test.go      4 tests  integrity, conformance,
                                                provider conformance,
                                                runner-level re-execution
                                                collision
```

Integrity tests validate index completeness and fixture well-formedness
before any execution; conformance tests execute every fixture against
the production executor and assert the declared expectations verbatim;
provider conformance re-executes every fixture against sqlite and
postgres. All ten tests passed on the final code state (fresh battery,
D-3 of this work unit).

## Provider Coverage

Both provider-conformance tests exercise the full fixture estate on
sqlite and postgres legs; the PostgreSQL legs ran and passed, not
skipped. Corpus estates introduced no new persisted artefact classes
and no new invocation surface.

## Calibration Discipline

Fixture expectations were calibrated against actual executor output:
governance_proposals counts observed from the real assessor (2 on the
evolution positive including a B-7 ACCESS evaluation, 1 on the quiet
positive, 0 on the dissonance positive), semantic observation tallies
from real foundation executions, and verbatim denial sentences from
the real denial paths. No expectation was adjusted to make a failing
fixture pass.

## Scope & Exclusion Compliance

Exclusions E-1..E-10 held throughout:

```text
E-1   no CP-4 certification execution
E-2   no governance authority
E-3   no record advancement
E-4   no lifecycle machinery
E-5   no distributed runtime
E-6   no ECOS-F:9 scope
E-7   no ECOS-F:11 operations
E-8   no understanding services
E-9   no RE-EVALUATE execution engine
E-10  no tranche certification determination
```

Corpus estates are additive: new files only, nothing existing modified,
no commits. Register Revision 11 unchanged. The assess surface's
read-only posture is enforced per fixture by the strict zero-delta
population invariant.

## CP-4 Feeding

```text
CP4-C2  determination correctness       the assessment, determination
                                        and foundation corpora verify
                                        executor correctness across
                                        positive, quiet, boundary,
                                        denial and negative coverage
                                        with exact class-count deltas
                                        and verbatim denial reasons
CP4-C7  evolution-candidate certification
                                        the determination corpus's
                                        crafted FF-EVOLUTION-CANDIDATE
                                        seed and the foundation corpus's
                                        candidate-consumption fixtures
                                        evidence the candidate flow
                                        end to end
```

Both destinations receive this corpus estate as consolidated evidence;
fresh re-execution at CP-4 certification remains the :7:5 obligation
(D-2, D-3 of this work unit).

## Conclusion

Three corpus estates — 42 fixtures, 22 seeds, 3 runners, 10 tests —
exist as executable, calibrated, provider-covered conformance evidence
against the real production executors, under strict read-only and
exact-delta discipline. S-1 is satisfied.

---

This report is submitted for the ECOS-F:7:4 Disposition Review. No
certification execution occurred (E-1); all thirteen standing pauses
remain unlifted; nothing herein is self-accepted.
