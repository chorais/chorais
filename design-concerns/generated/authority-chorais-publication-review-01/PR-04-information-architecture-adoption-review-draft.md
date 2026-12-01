# PR-04 Information Architecture Adoption Review

**AUTHORITY-CHORAIS-PUBLICATION-REVIEW-01 | DRAFT - PENDING REVIEW**  
**Recommendations only. No adoption or authority act is performed.**

## Overall recommendation

**Adopt With Reservation** as a documentation design baseline, not a deployed
site or proof of publication readiness. All nine documents are usable without
a demonstrated need to change their semantic design. Adoption **unchanged and
unqualified** is not recommended: preserve their source snapshot and attach
the subsequent KG/PR status, unimplemented controls and acceptance conditions.
No mandatory IA text amendment or rejection is established by this review.

KGF-01 does not show that the IA design lacks evidence/review links: IA-02,
IA-06 and IA-08 explicitly require them. It shows those controls are not
present at the older source entrances. IA-01's existing Markdown entrance
reaches all 33 pre-KG sources. Adopting that design is not implementing it.

## All nine deliverables

Each row is an adoption recommendation, not a new defect finding.
Related finding severity and current status remain in
[PR-02](PR-02-publication-blocker-assessment-draft.md) and
[PR-03](PR-03-knowledge-graph-findings-assessment-draft.md).

| IA Deliverable / Evidence | Recommendation | Why / evidence-based strengths | Reservation or condition / risk reduced |
|---|---|---|---|
| [IA-01 Site Hierarchy][I1] | Adopt With Reservation | Covers all 40 concepts and eight audience entrances; labels logical routes and distinguishes nesting from architecture | Retain Draft and proposed-URL labels; add current KG/PR evidence to any later candidate. Implement an entry bridge before release, reducing isolated older entrances (KGF-01; PRB-02) |
| [IA-02 Navigation Model][I2] | Adopt With Reservation | Five navigation modes and universal context/evidence/status contract address nonlinear entry; explicit base-path/offline design | Verify actual links, return routes, keyboard/no-JS access and status at each entry. Contract text is not test evidence (PRB-02/05/06) |
| [IA-03 Concept Routing Matrix][I3] | Adopt With Reservation | Forty LX targets, scope-qualified DM contexts, actual LX-03 adjacency and unchanged 320 audience codes | Retain U/starred labels and stage-only additions. Validate emitted anchors/reference parity; do not make prerequisites access controls (KGF-04/11) |
| [IA-04 Reader Journeys][I4] | Adopt With Reservation | Eight distinct six-field routes preserve common definitions/scenario, architect shortcut and manager programme entrance | Conceptual completion is not operator competence; routes remain untested. Keep scope reminders and evidence access at every stop (KGF-06/11) |
| [IA-05 Search And Discovery][I5] | Adopt With Reservation | Canonical-first lookup, sense choices, exact RegistryHub identity, replay scope chooser and honest no-answer/failure states | Test the actual published lookup surface and enabled search; never turn query examples into observed behaviour or cross-concept redirects (PRB-05/06) |
| [IA-06 Cross-Link Strategy][I6] | Adopt With Reservation | Nine section plans distinguish required/context/related/contrast links; all LX-02 constraints incorporated; captions required | Verify emitted links and scope qualifiers, not just Markdown targets. Preserve return paths without creating inverse semantic edges (KGF-01/05) |
| [IA-07 Website Risk Register][I7] | Adopt With Reservation | Twenty prospective hazards identify status, alias, evidence and interpretation risks without asserting vulnerabilities | Its High/Moderate/Low editorial scale is not this review's severity scale. Reassess risk disposition after a candidate exists; do not mark proposed mitigations complete |
| [IA-08 Traceability Architecture][I8] | Adopt With Reservation | Four trace models, worked examples, source hashes and disclosure-aware unavailable-evidence treatment directly address preservation needs | Implement and test the shared panel; no automatic evidence mirror. Include KG/PR history in a subsequent candidate overlay rather than rewriting the historical manifest (PRB-02/03/04/06) |
| [IA-09 Readiness Assessment][I9] | Adopt With Reservation | Correctly distinguishes source-design suitability from release evidence and already concludes Not Ready | Preserve its historical scope: P3 passed only for original FR, not the later KG scope. Present KG-08 and this PR as subsequent assessments; never reuse historical P3 as current proof (KGF-01/10) |

## Meaning of unchanged adoption

The recommendation is to reuse the existing hierarchy, reference sources,
routes and controls, with explicit reservations. A later authorised candidate
needs current metadata, review links and tested implementation. Those are
publication integration work, not new runtime architecture or doctrine.
This assessment neither creates that candidate nor changes these nine files.

No evidence requires inventing edges to turn C01 into a navigation root,
merging RegistryHub into Registry, making managers take a compiler course,
or replacing the common definitions for different audiences.

Based on [KG-05][K5], [KG-08][K8] and [KG-09][K9], the relevant risk is
unimplemented presentation assurance, not a demonstrated semantic failure of
the proposed IA. Proposed controls are a reason to adopt conditionally, not a
reason to claim publication is ready.

[I1]: ../chorais-website-information-architecture-01/IA-01-site-hierarchy-draft.md
[I2]: ../chorais-website-information-architecture-01/IA-02-navigation-model-draft.md
[I3]: ../chorais-website-information-architecture-01/IA-03-concept-routing-matrix-draft.md
[I4]: ../chorais-website-information-architecture-01/IA-04-reader-journeys-draft.md
[I5]: ../chorais-website-information-architecture-01/IA-05-search-and-discovery-design-draft.md
[I6]: ../chorais-website-information-architecture-01/IA-06-cross-link-strategy-draft.md
[I7]: ../chorais-website-information-architecture-01/IA-07-website-risk-register-draft.md
[I8]: ../chorais-website-information-architecture-01/IA-08-traceability-architecture-draft.md
[I9]: ../chorais-website-information-architecture-01/IA-09-publication-readiness-assessment-draft.md
[K5]: ../chorais-knowledge-graph-validation-01/KG-05-navigation-failure-report-draft.md
[K8]: ../chorais-knowledge-graph-validation-01/KG-08-publication-readiness-validation-draft.md
[K9]: ../chorais-knowledge-graph-validation-01/KG-09-findings-register-draft.md
