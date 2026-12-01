# PSR-02 Existing Blocker Reclassification

**AUTHORITY-CHORAIS-PUBLICATION-STAGING-REVIEW-01 | DRAFT - PENDING REVIEW**  
**No authority, publication or adoption act**

## Interpretation

Rows retain [PR-02][P2] identities, current status and historical severity.
No finding is removed or downgraded. The new columns assess **stage blocking
effect**, not whether a stage has passed or the source defect has been fixed.

- **Yes:** the applicable control must be satisfied for that stage.
- **Conditionally:** the full original condition need not be completed, but a
  specified stage-scoped substitute must be checked and the residual recorded;
  without that evidence it still holds the affected candidate.
- **No:** the record does not currently block that stage.

These are proposed criteria. No risk acceptance, waiver or mitigation is
performed by labelling a cell Conditionally.

| Blocker | Current Status / Historical Severity | Draft Blocking? | Preview Blocking? | RC Blocking? | GA Blocking? | Justification / Required Stage Treatment |
|---|---|---|---|---|---|---|
| PRB-01 | Resolved / Moderate original wording concern | No | No | No | No | AM-01 applied and all four FR-03 checks passed. Preserve finding history; do not reopen wording merely because later route controls remain incomplete |
| PRB-02 | Open / Major confirmed source-navigation defect | Conditionally | Conditionally | Yes | Yes | Draft may use a checked, inseparable collection review/status index plus explicit KGF-01 notice. Preview needs tested primary concept-to-review/evidence routes, potentially via a shared hub; incomplete secondary journeys can remain. RC/GA require all promised entry/return routes to work with no unresolved candidate-level Major traceability failure |
| PRB-03 | Partially Resolved / Moderate temporal discoverability issue | Conditionally | Conditionally | Yes | Yes | Draft may use a dated current-disposition companion that travels with each independently shared unit; Preview must expose it from supported primary entries. Full entry/view coverage is required at RC/GA. Showing historical Open without a findable later AM disposition is not permitted at any stage |
| PRB-04 | Open / Major release-assurance hold | Yes | Yes | Yes | Yes | Permission for every disclosed record, excerpt, locator or notice is a floor, not RC polish. A small manually checked Draft source list may suffice; a comprehensive export mapping is needed as scope grows. Nonpublic evidence may use an authorised limit notice, never an assumed permission |
| PRB-05 | Open / Major export-assurance hold | Conditionally | Yes | Yes | Yes | A source/Markdown Draft need not have an HTML export or cross-host test matrix; it needs basic checks in its actual medium. Preview must test its chosen publication surface and primary reader tasks. RC needs full declared static-target, route and accessibility acceptance; GA adds release/maintenance assurance |
| PRB-06 | Open / Major status/presentation-assurance hold | Yes | Yes | Yes | Yes | Status, honest qualifiers and discoverable limitations cannot be deferred. Draft needs inspected distributed units and any exposed views, not hypothetical search/print modes. Preview checks primary views; RC/GA check every supported emitted mode comprehensively |

## Evidence and retained truth

PRB-02/03 derive from [KG-05][K5], [KG-06][K6] and
[KG-09 KGF-01/02][K9]. The 33-source probe remains Narrative 5/33,
LX-01 10/33, IA-01 33/33. The source finding stays true even if a future
wrapper compensates for it. Candidate-specific mitigation must be reviewed
and recorded; it does not close an unchanged source finding.

PRB-04/05/06 derive from [FR-02 RSV-02/09/10][F2],
[IA-08][I8] and [IA-09][I9]. Incomplete export/accessibility/route evidence
is expected pre-RC; its absence is not an observed failed website. Basic
usability, disclosure and truthful presentation still apply to whatever is
actually shared. No untested public destination is declared ready here.

[AM-01][AM] remains Satisfied for wording only. FR-01 FND-02/03, all
thirteen KG findings and their severities remain unchanged. The PR Major
release-gate ratings are historical review priorities; this proposal narrows
their early-stage application without relabelling them Minor or closed.

## Assessment of the original classification

The blockers were evidence-grounded. They were too broad **if read as a
blanket prohibition on every form of Draft publication**: full M-01/M-03/M-05
coverage is more naturally an RC acceptance expectation. PR already separated
confirmed defects from uncompleted assurance; its omission was an explicit
stage/medium distinction, not a discovery that its evidence was wrong.

Disclosure permission and non-misleading status were correctly treated as
release holds across stages. Their effort can scale down to a small Draft
scope, but their purpose cannot be deferred to RC or GA.

[P2]: ../authority-chorais-publication-review-01/PR-02-publication-blocker-assessment-draft.md
[K5]: ../chorais-knowledge-graph-validation-01/KG-05-navigation-failure-report-draft.md
[K6]: ../chorais-knowledge-graph-validation-01/KG-06-traceability-validation-draft.md
[K9]: ../chorais-knowledge-graph-validation-01/KG-09-findings-register-draft.md
[F2]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-02-reservations-register.md
[I8]: ../chorais-website-information-architecture-01/IA-08-traceability-architecture-draft.md
[I9]: ../chorais-website-information-architecture-01/IA-09-publication-readiness-assessment-draft.md
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
