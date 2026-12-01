# PSR-05 Information Architecture Adoption Impact

**AUTHORITY-CHORAIS-PUBLICATION-STAGING-REVIEW-01 | DRAFT - PENDING REVIEW**  
**No authority, publication or adoption act**

## Assessment

**IA adoption and publication readiness should remain separate.** This was
already the explicit position of [PR-04][P4] and [PR-09][P9]; staging does
not reverse it. It makes the separation more useful.

| Question | Advisory Answer | Evidence / Limit |
|---|---|---|
| Can IA be adopted before RC? | Yes, as a design baseline with reservations | PR-04 reviews all nine designs and establishes no mandatory semantic redesign. Design usefulness does not depend on complete export tests |
| Can IA be adopted before GA? | Yes | Waiting for maintenance/release assurance before selecting navigation design would confuse design and implementation |
| Can IA be adopted independently of publication? | Yes | Internal design/concept review can use it without distributing any public pages, exposing evidence or selecting a publication stage |

These are recommendations about permissible sequencing, not acts adopting
the IA. No new authority holder or adoption procedure is created.

## Effect on the existing nine recommendations

Retain **Adopt With Reservation** for every IA deliverable:

| Deliverable | Existing recommendation retained | Staging consequence |
|---|---|---|
| IA-01 Site Hierarchy | Adopt With Reservation | A bounded Draft need not implement the complete sitemap; its actual included scope must be declared |
| IA-02 Navigation Model | Adopt With Reservation | The page contract remains the full design target; early-stage collection/hub substitutes must be explicit, not falsely reported as its implementation |
| IA-03 Concept Routing Matrix | Adopt With Reservation | Forty mappings remain the complete-package reference; do not turn an early subset into a new ontology |
| IA-04 Reader Journeys | Adopt With Reservation | Eight proposed routes remain valid design inputs; an unimplemented path is labelled, not advertised as tested |
| IA-05 Search And Discovery | Adopt With Reservation | Search can be absent at Draft/Preview if stated and lookup works; no semantic alias merge is allowed when it is offered |
| IA-06 Cross-Link Strategy | Adopt With Reservation | Stage-scoped navigation is not a change to semantic relationships or distinctions |
| IA-07 Website Risk Register | Adopt With Reservation | Reassess exposure by stage; prospective controls do not become completed mitigations |
| IA-08 Traceability Architecture | Adopt With Reservation | Disclosure and honest availability apply always; comprehensiveness of route testing grows toward RC |
| IA-09 Readiness Assessment | Adopt With Reservation | Retain its dated Not Ready assessment and original scope. New stage-qualified advice belongs beside it, not in rewritten history |

No evidence demands changing these recommendations. Existing source/design
claims remain draft, and the complete IA's promised scope remains the target
for any complete-package RC.

## Avoiding an implicit IA amendment

[IA-02][I2] expects every projected page to expose context, review and status.
This review proposes that a limited Draft collection may instead supply a
checked, inseparable index and current-disposition companion. That is a
**declared early delivery limitation or proposed exception to full IA
conformance**, not a claim that the IA already permits an unnoticed omission.
Any actual exception needs a separately recorded scope/risk decision.

The same applies to deferred search or an undeclared hosting mode. Staging
cannot silently delete IA commitments or grant an untested artifact the
complete-package Preview/RC label. [PSR-03](PSR-03-mandatory-condition-reclassification-draft.md)
sets the distinction between reduced early checks and the full target.

No adoption-with-reservations recommendation for Foundations, Lexicon or
Dependency is changed. Publication-stage selection is an additional decision,
not an authority upgrade for any package.

[P4]: ../authority-chorais-publication-review-01/PR-04-information-architecture-adoption-review-draft.md
[P9]: ../authority-chorais-publication-review-01/PR-09-adoption-recommendation-draft.md
[I2]: ../chorais-website-information-architecture-01/IA-02-navigation-model-draft.md
