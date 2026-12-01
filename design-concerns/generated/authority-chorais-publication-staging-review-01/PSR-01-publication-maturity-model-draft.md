# PSR-01 Publication Maturity Model

**AUTHORITY-CHORAIS-PUBLICATION-STAGING-REVIEW-01 | 2026-12-01**  
**DRAFT - PENDING REVIEW | No authority, publication or adoption act**

## Assessment

Recommend recognising **Draft, Preview, Release Candidate (RC) and General
Availability (GA)** for documentation delivery. Keep Ready/Not Ready as a
decision **within a named stage and candidate scope**, not the only corpus
classification. An unqualified Ready label would conceal important differences.

**The current corpus is pre-RC.** Its central explanations and IA design
exist; its publication controls are not all implemented or validated. This is
normal development evidence, not proof that no early-stage publication is
possible. It also does not establish that an actual Draft release has passed
even the minimum controls proposed here.

This is a proposed publication model, not recovered Chorais doctrine, an
adopted lifecycle policy or an amendment to the IA. The rationale follows
[PR-02][P2]'s distinction between confirmed defects and assurance holds,
[PR-08][P8]'s target-specific tests, [KG-05][K5]'s actual source-link defect
and [IA-02][I2]/[IA-08][I8]'s presentation controls.

## Four proposed levels

| Level | Purpose | Audience | Expected Quality | Allowed Limitations | Publication Expectations |
|---|---|---|---|---|---|
| Draft | Expose provisional understanding for examination and feedback | Explicitly addressed reviewers and early readers; may be public only when authorised | Coherent, readable, source-identifiable and visibly provisional; known defects named | Incomplete routes, absent interactive search, no HTML export, untested comprehension and unfinished non-core presentation, within declared limits | Versioned source/Markdown or simple static collection; working entry/status/evidence index; basic readability and link checks in the form actually shared; disclosure controls and Draft notices |
| Preview | Let intended readers try a usable, scoped publication experience | Early adopters and representative target audiences, not only assisted reviewers | Primary reading, definition, review and evidence routes work on the chosen publication surface | Secondary routes/features incomplete, broader compatibility/accessibility audit pending, known non-core defects disclosed | Tested primary routes, basic keyboard/text access, source/status visibility at supported entries, feedback mechanism and known-limit list; no near-final conformance claim |
| Release Candidate | Validate a near-final documentation release against declared acceptance commitments | Evaluators and the intended release audiences | Content and delivery candidate identified; complete tests for promised routes, modes, evidence and accessibility expectations | Explicit non-blocking reservations; source/implementation/empirical uncertainty outside the claims made | Reproducible candidate, recorded acceptance tests and finding dispositions; no unresolved Critical/Major defect in the candidate's promised reader tasks; changes trigger proportionate retesting |
| General Availability | Offer a stable, maintained documentation edition for its stated scope | General intended readership | RC evidence plus stable release identity, maintained navigation/citations and an operational correction process | Honest bounded conceptual scope and disclosed non-material limitations; no need to ratify every source claim | Recorded release decision outside this review, stable version/citation policy, declared support scope, feedback/correction ownership and tested update/recovery procedure |

GA adds publication maintenance and stable reference expectations, not a
claim that Chorais software is GA, every concept is ratified or every
technical/empirical question has been answered. It may document draft
concepts if their status and review context remain unmistakable.

## Independent axes

Record separately:

1. **Content status:** Draft, source-specific status, uncertainty and review scope.
2. **Publication stage:** proposed delivery maturity for a particular version,
   audience, medium and supported targets.
3. **Stage readiness:** assessed against that stage's gates, with evidence date.
4. **Authority/disclosure decision:** an external act, never implied by the above.

For example, a GA documentation edition can accurately describe an explicitly
Draft proposal without ratifying it. Conversely, an authoritative source
does not validate a broken Preview link. Draft publication need not be private;
public availability never relaxes disclosure obligations.

## Minimum controls at every stage

An authorised sharing scope; clear provisional/source/publication statuses;
no unsupported or misleading claims; identifiable sources or authorised
evidence-limit notices; discoverable findings/reservations/current disposition;
basic usable access in the medium actually distributed; and a versioned
snapshot with an explicit known-limit record.

These are not a demand for all RC tests at Draft. For a bounded Draft,
a checked collection index and packaged review/status notices can compensate
for incomplete concept-local routing. A warning alone cannot compensate for
unreadable content, unavailable essential review evidence or unauthorised
disclosure. Independently shareable units must carry their own status and
context path; a distant homepage warning is insufficient.

## Scope and evidence record

All ten PR reports are reviewed; [PR-01's source/output map][P1] resolves
PR-01 through PR-10. Particular inputs are KG-05/06/08/09/10, IA-02/05/08/09,
FR-01/02/03/05 and [AM-01][AM]. Full readings from the preceding commissions
are reused where source hashes are unchanged; stage-relevant passages and
status are re-examined. No fresh primary-source, implementation, reader or
rendered-publication audit is claimed.

The [manifest](validation-manifest.json) preserves 53 source snapshots:
the 43 inherited corpus artefacts plus ten PR reports. The same assistant
generated substantial prior material and performs this review; it is not
independent assurance. Only PSR reports and their manifest are created.

## Output map

1. [PSR-01 Maturity Model](PSR-01-publication-maturity-model-draft.md)
2. [PSR-02 Blockers](PSR-02-existing-blocker-reclassification-draft.md)
3. [PSR-03 Conditions](PSR-03-mandatory-condition-reclassification-draft.md)
4. [PSR-04 Reservations](PSR-04-reservation-classification-draft.md)
5. [PSR-05 IA Adoption](PSR-05-information-architecture-adoption-impact-draft.md)
6. [PSR-06 Evidence Governance](PSR-06-evidence-governance-assessment-draft.md)
7. [PSR-07 Stage Matrix](PSR-07-publication-stage-decision-matrix-draft.md)
8. [PSR-08 Alternative Outcomes](PSR-08-alternative-publication-outcomes-draft.md)
9. [PSR-09 Staging Risks](PSR-09-staging-risks-draft.md)
10. [PSR-10 Recommendation](PSR-10-recommendation-draft.md)

[P1]: ../authority-chorais-publication-review-01/PR-01-executive-summary-draft.md
[P2]: ../authority-chorais-publication-review-01/PR-02-publication-blocker-assessment-draft.md
[P8]: ../authority-chorais-publication-review-01/PR-08-publication-conditions-draft.md
[K5]: ../chorais-knowledge-graph-validation-01/KG-05-navigation-failure-report-draft.md
[I2]: ../chorais-website-information-architecture-01/IA-02-navigation-model-draft.md
[I8]: ../chorais-website-information-architecture-01/IA-08-traceability-architecture-draft.md
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
