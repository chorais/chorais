# PR-02 Publication Blocker Assessment

**AUTHORITY-CHORAIS-PUBLICATION-REVIEW-01 | DRAFT - PENDING REVIEW**  
**Review only. No authority decision.**

## Classification

Blocker IDs are this review's finding IDs. Each row gives origin/source
artefacts, evidence, related findings, publication severity, review outcome,
current status and impact. Severity follows the commissioned publication
model: Major means hold release until addressed. Original FR/KG severities
are not silently changed. Open assurance gates are not observed website defects.

| Blocker ID | Description | Origin / Source Artefacts and Evidence References | Related Findings | Severity | Review Outcome / Publication Impact | Current Status |
|---|---|---|---|---|---|---|
| PRB-01 | Ambiguous Level 4 federation/prevention rationale | Review / Foundations: [FR-03][FR3], [applied Level 4][EF4], [AM-01][AM] | FND-01; AM-01; KGF-02 | Moderate, original wording concern | All four wording criteria pass; this no longer blocks the amended text. Historical FND-01 remains valid for its snapshot | Resolved |
| PRB-02 | Review/reservation/current-status bridge unavailable from older source entrances | Foundations / Lexicon / Knowledge Validation: [KG-05][KG5], [KG-06][KG6], [KG-09 KGF-01][KG9]; [IA-02][IA2]/[IA-08][IA8] describe the missing presentation controls | KGF-01; KGF-02; RSV-05 | Major | Confirmed source-navigation defect. Hold unassisted combined publication until actual supported entry routes reach scoped review and reservations and return to reading | Open |
| PRB-03 | Historical Open AM statements lack a locally discoverable subsequent disposition | Review / Lexicon / Dependency / IA / Knowledge Validation: FR-03, [LX-05 TG-21][LX5], [DM-07][DM7], AM-01, IA-08; KGF-02 | FND-01; AM-01; KGF-02; PRB-02 | Moderate | Text correction and IA overlay exist; old entrances still obscure them. Not an independent Major defect, but must be covered by the mandatory status/bridge treatment | Partially Resolved |
| PRB-04 | No established authorised evidence-disclosure and public-destination treatment | Review / IA / Knowledge Validation: [FR-02 RSV-01/02][FR2], [FR-04 gates][FR4], [IA-08 disclosure model][IA8], [KG-08][KG8] | RSV-01/02; KGF-10 | Major, release-gate assessment | Provenance exists locally; publication permission and usable public provenance treatment do not follow. Hold affected content until an authorised destination, notice or summary is established | Open |
| PRB-05 | Intended static output and target-specific validation not supplied | Review / IA / Knowledge Validation: FR-02 RSV-09, [IA-09][IA9], KG-08, [KG-09][KG9] | RSV-02/09; KGF-10 | Major, release-gate assessment | No candidate establishes rewritten routes/anchors, root/project-prefix/offline navigation, accessible tables/diagrams or lookup behaviour. Absence of assurance, not evidence of broken implementation | Open |
| PRB-06 | Status, qualifiers and reservations not verified in actual publication views | Review / IA / Knowledge Validation: FR-02 RSV-10, IA-02 page contract, [IA-06][IA6], IA-08, KG-08 P5/P6/P10 | FND-02; KGF-02/05/10; PRB-03/05 | Major, release-gate assessment | Source safeguards exist; release must show Draft/source/publication separation and current findings/limitations at direct entries, figures, results and print views. Not a new source contradiction | Open |

PRB-02/03 share a discoverability cause; PRB-05/06 share export evidence.
These are six traceable review records, not six independent defects.
There is **one confirmed open Major source defect**, inherited as KGF-01.
PRB-04/05/06 are separately scoped release holds; they do not upgrade the
KGF-10 Moderate source finding to a different historical severity.

## Original findings and mandatory amendment disposition

| Finding | Source / evidence | Current review outcome | Publication treatment |
|---|---|---|---|
| FND-01 | [FR-01][FR1], FR-03 and AM-01 | Required wording correction satisfied; four checks confirmed against current Level 4 | PRB-01 resolved; preserve historical finding and discoverable later disposition under PRB-03 |
| FND-02 | FR-01 governance projection/caption finding; [Graph][G] E14/E15/E16 | Minor recommendation retained; no closure claimed | Complete captioned document non-blocking. Extracted figures must preserve scope and catalogue access under PRB-06 |
| FND-03 | FR-01 memory clarity finding; LX-05 TG-06 | Minor recommendation retained; no closure claimed | Non-blocking explanation improvement; do not infer a new meaning of context-free |
| AM-01 | FR-03 sole mandatory textual amendment; AM-01 applied rationale and checks | Satisfied for wording only; same-assistant assurance limitation retained | No other mandatory textual amendment established by FR. New navigation/release conditions do not reopen this correction |

## Remaining reservations: all ten retained

| Reservation | Current disposition | Publication consequence |
|---|---|---|
| RSV-01 | Reported upstream provenance, not a fresh source audit | Retain evidence/review scope; a full primary-source audit is not universally required for a labelled conceptual draft |
| RSV-02 | Approved public evidence mapping not supplied | PRB-04/05 mandatory gate; no automatic public mirror |
| RSV-03 | Audience comprehension untested | Non-blocking reservation; do not claim empirical placement success |
| RSV-04 | Implementation/recovery/interoperability unverified | Non-blocking for conceptual scope; no operational guarantees |
| RSV-05 | Semantic graph is not an outward navigation tree | IA design addresses the model issue; PRB-02 still open in current source entrances |
| RSV-06 | Detailed memory policy unspecified here | Non-blocking scope limit; no invented owner/policy |
| RSV-07 | Origins remain interview-sourced | Non-blocking if labelled; no corroborated-history claim |
| RSV-08 | ROI, reasoning, trust and recurrence evidence absent | Non-blocking if unknown/intended outcomes remain explicit |
| RSV-09 | Renderer/accessibility/export not tested | PRB-05 mandatory gate for actual publication presentation |
| RSV-10 | Draft/review do not confer authority | PRB-06 presentation gate; any later publication act remains external |

The origin set covers Foundations, Review, Lexicon, Dependency, IA and
Knowledge Validation. No unrelated implementation requirement is imposed.
Recommendations and acceptance evidence are in
[PR-08](PR-08-publication-conditions-draft.md); recommendations reduce
misleading status, inaccessible review and unauthorised disclosure risks.

[FR1]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-01-findings-report.md
[FR2]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-02-reservations-register.md
[FR3]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-03-required-amendments.md
[FR4]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-04-website-integration-recommendation.md
[EF4]: ../../../docs/foundations/documentation-entry-framework-draft.md#level-4---boundaries
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
[G]: ../../../docs/foundations/foundation-concept-graph-draft.md
[LX5]: ../../../website/chorais/generated/foundations-lexicon/LX-05-terminology-gap-report-draft.md
[DM7]: ../chorais-concept-dependency-matrix-01/DM-07-documentation-navigation-recommendations-draft.md
[IA2]: ../chorais-website-information-architecture-01/IA-02-navigation-model-draft.md
[IA6]: ../chorais-website-information-architecture-01/IA-06-cross-link-strategy-draft.md
[IA8]: ../chorais-website-information-architecture-01/IA-08-traceability-architecture-draft.md
[IA9]: ../chorais-website-information-architecture-01/IA-09-publication-readiness-assessment-draft.md
[KG5]: ../chorais-knowledge-graph-validation-01/KG-05-navigation-failure-report-draft.md
[KG6]: ../chorais-knowledge-graph-validation-01/KG-06-traceability-validation-draft.md
[KG8]: ../chorais-knowledge-graph-validation-01/KG-08-publication-readiness-validation-draft.md
[KG9]: ../chorais-knowledge-graph-validation-01/KG-09-findings-register-draft.md
