# ECOS-F:7:4
# D-4 Doctrine Preservation Report (S-5)

## Status

Deliverable of ECOS-F:7:4 "Corpus & CP-4 Preparation" (Part II of the
Combined ECOS-F:7:3 Acceptance Determination & ECOS-F:7:4 Commissioning
Authority Act; third Fugue-Fast AF-2 activity). This report records the
preservation posture of the seven governance doctrines as observed IN
THE CORPUS — the three certification-corpus estates introduced by this
work unit. Every claim below is backed by an executable corpus test in
`internal/assessment/corpus_test.go`,
`internal/determination/corpus_test.go` and
`internal/evolution/corpus_test.go` (10 new tests over 42 fixtures and
22 seeds, sqlite + postgres provider legs per estate).

This work unit added corpus estates and corpus runners only: no
production code, no store change, no new invocation surface and no new
persisted artefact classes. The doctrine posture below is therefore a
preservation posture: nothing was added to or removed from any
doctrine; the corpus makes the existing doctrine obligations
mechanically observable against fixed, calibrated evidence.

## Corpus Estates (evidence base)

```text
tests/fixtures/assessment/    index + 14 fixtures + 7 seeds
internal/assessment/corpus_test.go
                              3 tests: TestAssessmentCorpusEstateIntegrity,
                              TestAssessmentCorpusConformance,
                              TestAssessmentCorpusProviderConformance
                              (sqlite + postgres legs)

tests/fixtures/determination/ index + 15 fixtures + 5 seeds
                              (incl. hand-crafted FF-EVOLUTION-CANDIDATE)
internal/determination/corpus_test.go
                              3 tests: EstateIntegrity, Conformance,
                              ProviderConformance (sqlite + postgres legs)

tests/fixtures/foundation/    index + 13 fixtures + 10 seeds
internal/evolution/corpus_test.go
                              4 tests: EstateIntegrity, Conformance,
                              ProviderConformance,
                              TestFoundationCorpusReExecutionCollision
                              (runner level)

Totals: 42 fixtures, 3 runners, 10 new tests, 22 seeds
```

Fixture calibration discipline: every fixture was calibrated against
actual executor output — `governance_proposals` counts, semantic
observation tallies and verbatim denial sentences are asserted
byte-faithfully. No fixture was weakened to pass.

## D-1 — Schema ≠ Governance — PRESERVED

The corpus negatives prove schema-layer enforcement without any
governance outcome. Determination and foundation corpus fixtures carry
ET-1 rule assertions at the contract layer:

```text
ET-1 rules exercised by corpus negatives:
  E-UNKNOWN-FIELD          E-MISSING-REQUIRED        E-CARDINALITY
  E-REF-TYPING             E-ENUM-MEMBERSHIP         E-MALFORMED-VALUE
  E-YAML-PROFILE           E-VERSION                 E-EVIDENCE-SUBJECT-MISMATCH
```

Each negative asserts the specific schema violation code and no
governance outcome. The boundary fixture `det-boundary-record-identity-collision`
asserts ET-1 at the store identity level (operation `persist`, empty
rule) — record identity is enforced below any rule evaluation, without
granting anything.

```text
evidence: corpus negative fixtures across all three estates;
          det-boundary-record-identity-collision (store-identity ET-1)
```

## D-2 — Engines Propose / Governance Decides — PRESERVED

The doctrine is mechanically expressed in the corpus as the executor
split. Determination fixtures declare executor `propose|determine`:
propose executions produce proposal artefacts; determine executions
produce governance outcomes via the executor — never the reverse.

- Assessment fixtures produce proposals only; no assessment fixture
  contains a grant path.
- The foundation corpus re-executes the propose-class foundation
  surface against the realised estate; the persisted FD trigger-event
  record carries the process outcome, not an epistemic outcome.

```text
evidence: determination fixtures (propose|determine executor split);
          assessment fixtures (proposals only); foundation corpus
          re-execution
```

## D-3 — Trust Never Cached — PRESERVED

The foundation smoke/chain evidence in the corpus shows trust resolved
at use on every execution:

```text
trust_resolved: None     consumed: true     evaluations per execution
never cached across executions
```

The no-cache test estate from :7:1..:7:3 is unchanged in this work
unit and remains green in the fresh battery. The corpus adds no trust
surface; it observes the certified per-execution trust consumption in
the fixture-driven executions.

```text
evidence: foundation corpus trust observations (resolved-at-use,
          consumed, per-execution); :7:1..:7:3 no-cache estate intact
```

## D-4 — Visibility Evaluated At Access — PRESERVED

Visibility is exercised per execution in the corpus. The foundation
corpus asserts denial on unrealised candidates and on visibility-denied
access — content-free denial, nothing persisted. On the FA-ASSERTION
visibility-gated positive path, visibility evaluation is observable in
the outcome:

```text
FA-ASSERTION visibility-gated positives:
  evolution positive     governance_proposals 2 (incl. B-7 ACCESS evaluation)
  quiet positive         governance_proposals 1
  dissonance positive    governance_proposals 0
```

The corpus therefore observes the B-7 ACCESS evaluation executing at
access time, not as a cached or pre-computed posture.

```text
evidence: FA-ASSERTION gated positives (governance_proposals 2/1/0);
          visibility-denied denial fixtures (content-free, nothing
          persisted)
```

## D-5 — Discovery Never Grants — PRESERVED

Discovery fixtures in the corpus battery remain zero-grant. The CP-3
discovery estate is preserved: every discovery fixture execution holds
the strict zero-delta population invariant on every record class —
no discovery execution changes the population of any class.

```text
evidence: discovery fixtures in the corpus battery (zero-delta
          invariants on every record class)
```

## D-6 — Query Never Grants — PRESERVED

Query fixtures in the corpus battery remain zero-grant. The CP-3 query
estate is preserved under the same zero-delta invariant discipline: a
query execution reads and grants nothing.

```text
evidence: query fixtures in the corpus battery (zero-delta invariants
          on every record class)
```

## D-7 — Assessment Never Grants — PRESERVED

The assessment corpus is the direct executable expression of the
charter D-7 doctrine:

- Assessment fixtures produce proposals only; zero grant paths exist
  in the estate.
- The assess surface is read-only: a **strict zero-delta population
  invariant on every record class** holds for every fixture — an
  assessment execution changes nothing in the store.
- Determination fixtures separate propose (proposal artefacts) from
  determine (governance outcome via executor), so the assessment layer
  never crosses into determination or governance outcomes.

```text
evidence: 14 assessment fixtures + 7 seeds; strict zero-delta
          invariant on every record class per fixture; zero grant paths
```

## Zero-Grant-Path Posture

The zero-grant-path posture is unchanged from :7:3. The corpus adds no
grant path anywhere: assessment is read-only (strict zero-delta),
discovery and query are zero-delta, propose produces proposals only,
determine produces governance outcomes only via the executor, and the
foundation surface persists only the FD trigger-event record with the
exact fixture-declared class-count deltas.

## Doctrine Obligations Remain Executable

The doctrine obligations remain **executable (tests), not declarative**.
Each doctrine posture above is carried by named corpus tests asserting
fixture-calibrated evidence against the live executor — the corpus
re-proves the doctrines on every `go test ./...` run rather than
asserting them in prose. Nothing in this work unit converted a
doctrine from executable to declarative form.

## Doctrine Posture Statement

```text
D-1 Schema ≠ Governance                    PRESERVED (corpus evidence)
D-2 Engines Propose / Governance Decides   PRESERVED (corpus evidence)
D-3 Trust Never Cached                     PRESERVED (corpus evidence)
D-4 Visibility Evaluated At Access         PRESERVED (corpus evidence)
D-5 Discovery Never Grants                 PRESERVED (corpus evidence)
D-6 Query Never Grants                     PRESERVED (corpus evidence)
D-7 Assessment Never Grants                PRESERVED (corpus evidence)
```

No doctrine change, weakening or migration was identified or made. S-5
(doctrine preservation through the corpus) is evidenced.

---

This report is submitted for the ECOS-F:7:4 Disposition Review. All
thirteen standing pauses remain unlifted.
