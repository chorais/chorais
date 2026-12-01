# KG-10 Validation Summary

**CHORAIS-KNOWLEDGE-GRAPH-VALIDATION-01 | DRAFT - PENDING REVIEW**

## Result

**The core account explains its purpose and resists the principal conceptual
collapses. The combined corpus is not fully self-navigable from its existing
foundation/term entrances, and public self-service readiness is not established.**

This is an adversarial source review by the same assistant that generated
much of the corpus, not independent human, external or separately staffed
assurance. Cases were manually authored and judged against cited material;
rendering and arithmetic were automated. Passing report checks does not prove
Chorais correct or certify implementation.

## Scope and method

System under test: 33 Markdown artefacts, comprising five Foundations drafts,
five FR reports, five LX outputs, eight DM outputs, nine IA outputs and the
subsequent AM-01 application/review record. All were included in the source
inventory and link probe. Existing semantics/readings from the preceding
commissions were reused; remaining term-entry details were inspected.

Input hashes and question/score data are recorded in
[validation-manifest.json](validation-manifest.json). Primary F/R records
outside this set remain reported provenance, not a new source/implementation
audit. These are commission-specific explanatory artefacts; the test does
not impose canonical DOCS-V1 schema conversion, degree quotas or generated
website directories on them.

For each question: identify the concept; inspect its source/related material;
state the bounded answer or insufficiency; record navigation and evidence
limitations; score the four dimensions. New KG report links are not counted
as existing routes in the source corpus.

## Question outcomes

Exactly 200 distinct questions were assessed:

| Category | Questions |
|---|---:|
| Foundations | 40 |
| Architecture | 30 |
| Registry | 30 |
| Replay | 20 |
| Memory | 20 |
| Federation | 20 |
| Programme | 10 |
| Audience | 10 |
| Adversarial | 20 |

| Answerable? | Count | Share |
|---|---:|---:|
| Yes | 160 | 80% |
| Partial | 12 | 6% |
| No | 28 | 14% |

Yes means an answer is supported, not that a question's premise is true.
No means the requested substantive information is not supplied, not that
the capability is impossible. Many No results expose intentional specification,
implementation or empirical limits; they are not automatically defects.

## Overall scores

Scale 0-5: Absent, Very Weak, Weak, Adequate, Strong, Excellent.
Use [KG-02's rubric](KG-02-challenge-evaluation-matrix-draft.md#method-and-score-interpretation).

Each suite's row averages questions citing it as primary **or supporting**
evidence. Subsets overlap and contain different question mixes; these are
associated-case summaries, **not independent suite-quality rankings**.
Combined averages all 200 cases once. Overall is the equally weighted mean
of the four unrounded dimension means, displayed to two decimals.

| Corpus | Associated Questions | Answerability | Navigation | Traceability | Anti-Collapse Protection | Overall |
|---|---:|---:|---:|---:|---:|---:|
| Foundations | 165 | 4.04 | 4.32 | 4.00 | 4.89 | 4.31 |
| Reviews | 35 | 3.03 | 3.69 | 4.00 | 4.91 | 3.91 |
| Lexicon | 170 | 4.00 | 4.29 | 4.00 | 4.88 | 4.29 |
| Dependency Matrix | 22 | 4.82 | 3.95 | 4.00 | 4.95 | 4.43 |
| Website IA | 40 | 3.83 | 3.58 | 4.00 | 4.85 | 4.06 |
| Combined Corpus | 200 | 4.01 | 4.22 | 4.00 | 4.88 | 4.28 |

These are ordinal inspection judgments, not calibrated metrics or observed
reader success. Traceability scores uniformly remain 4: cited source/limit
endpoints are strong within the bounded corpus, but require qualified joins
and do not independently verify upstream evidence. This uniform dimension
does not discriminate route completeness; the stricter chain test in KG-06
does. No aggregate score overrides a Major finding or publication gate.

## Strongest survival evidence

- All 40 concepts retain definition, distinction, scoped relationships,
  eight audience notes, evidence and source-review coverage at a bounded level.
- All 63 LX-02 constraints have explicit question coverage, including all
  twelve BR entries through their existing crosswalk.
- Ten requested collapse attempts: eight Strong, two Moderate, none Weak.
  The Moderate cases concern Discovery/Selection application and the
  process/stage Resolution explanation, not newly invented equalities.
- The applied Level 4 wording now explicitly distinguishes explanation from
  implementation enforcement. AM-01 remains satisfied.
- Draft/source/publication statuses, hypothetical examples and important
  outcome/implementation limits remain explicit in the full material.

## What broke or remains insufficient

| Finding group | Result |
|---|---|
| KGF-01 | Major source-navigation/review-bridge failure: Narrative reaches 5/33 documents, LX-01 10/33, IA-01 33/33. All 40 lexicon-start review chains require an unlinked join despite complete source endpoints. |
| KGF-02/04/10 | Three Moderate records: subsequent-status discovery, process/stage explanation effort, and incomplete public-release evidence. |
| KGF-03/05 | Two Minor clarity records: context-free terminology and caption-dependent governance scope. |
| KGF-06/07/08/09/11/12/13 | Seven Observations: technical depth, memory policy, practical federation, empirical/history evidence, audience studies, record precedence and operational replay/recovery limits. |

**Severity totals:** Critical 0; Major 1; Moderate 3; Minor 2; Observation 7.
No Critical doctrinal contradiction was established. The Major finding is
new evidence from the expanded corpus navigation scope, not a rewrite of the
original Foundations review's zero-Major snapshot.

All 761 scanned original local targets/anchors resolve. Link correctness is
not reachability from every entry, public disclosure permission or a website
test. File-browser/manual lookup can bypass some gaps; that does not make
the existing explicit link chain complete.

## Ten commissioned validation checks

| Check | Result and evidence |
|---|---|
| 1. Exactly 200 questions | Checked: KG-01/KG-02 one-to-one IDs, required category counts |
| 2. Major concept families covered | Checked: all 40 C identifiers appear in cases and coverage/trace tables |
| 3. Every distinction tested | Checked: 63-row AC crosswalk plus ten explicit collapse attempts in KG-04 |
| 4. Every audience represented | Checked: Q171-Q178 and source/IA route comparisons cover all eight |
| 5. Major findings traceable | Checked: all 13 KG-09 records carry questions, concepts, affected artefacts, evidence, severity and recommendation |
| 6. Severity justified | Checked: each finding states an evidence-based reason; intentional limits remain Observations |
| 7. Every gap has evidence | Checked: question outcomes and finding records specify looked/found/insufficient material |
| 8. Review findings visible | Checked: FND-01 history and AM closure preserved; FND-02/03 carried without silent closure |
| 9. Reservations visible | Checked: FR-02 RSV-01 through RSV-10 remain linked and unresolved as recorded |
| 10. No new doctrine | Checked at review level: no source repair, implementation inference, new concept/edge or invented policy |

Mechanical validation results are persisted in the manifest. Question realism,
scope interpretation and severity remain review judgments with the stated
evidence and authorship limits; they are not machine proofs.

## Disposition and output map

**Review disposition:** Completed with findings and retained uncertainties.  
**Publication readiness:** Not Ready.  
**Integration recommendation:** Review First.  
**Repairs performed:** None; all 33 input hashes remain unchanged.

1. [KG-01 Questions](KG-01-challenge-question-corpus-draft.md)
2. [KG-02 Evaluations](KG-02-challenge-evaluation-matrix-draft.md)
3. [KG-03 Ambiguities](KG-03-ambiguity-catalogue-draft.md)
4. [KG-04 Anti-collapse tests](KG-04-anti-collapse-stress-test-draft.md)
5. [KG-05 Navigation failures](KG-05-navigation-failure-report-draft.md)
6. [KG-06 Traceability](KG-06-traceability-validation-draft.md)
7. [KG-07 Coverage](KG-07-knowledge-coverage-assessment-draft.md)
8. [KG-08 Publication validation](KG-08-publication-readiness-validation-draft.md)
9. [KG-09 Findings](KG-09-findings-register-draft.md)
10. [KG-10 Summary](KG-10-validation-summary-draft.md)

The corpus can expose its limitations and defend core distinctions. This
exercise does not establish that every concept can be mastered, every route
is self-discoverable or public readers can verify all evidence without help.
