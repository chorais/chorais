# DPC-07 Draft Package Traceability Review

**AUTHORITY-CHORAIS-DRAFT-PUBLICATION-CANDIDATE-01 | DRAFT - PENDING REVIEW**  
**No authority, publication, ratification or adoption act**

Recommendation **DPR-07**, in the
[DPC-10 register](DPC-10-draft-publication-recommendation-draft.md#recommendation-register).
Allowed scores: Strong / Adequate / Weak / Insufficient.

## Finding DPT-01

**Existing source-only reader chain: Weak. Actual candidate route assurance:
Insufficient. Source endpoint coverage: Adequate for the declared remit.**
The proposed controls could make the bounded Draft chain adequate, but that
is an acceptance target, not a result.

- **Evidence sources/references:** [KG-06 all forty chains][K6],
  [KG-05 source reachability][K5], [LX-01][X1], [LX-03][X3],
  [FR-01][F1], [FR-02][F2], [AM-01][AM]; candidate-specific raw-link
  probe recorded in [DPC-01](DPC-01-candidate-definition-draft.md).
- **Related findings:** KGF-01/02/10; FND-01/02/03; RSV-01/02/05/09/10.
- **Severity:** Major, inherited reader-path defect; no source regrading.
- **Publication impact:** no immediate self-directed Draft readiness claim.
  A checked package-specific bridge can support later Draft sharing without
  first completing the whole IA.

## Required reader chain

| Leg | Source Endpoint / Evidence | Current Source-Level Score | Actual Candidate Delivery |
|---|---|---|---|
| Concept -> Definition | LX-01 C01-C40 stable sections, using existing definitions | Strong | Not assembled/tested |
| Definition -> Relationships | LX-03 exact E01-E47 and Graph scope catalogue; LX-02 distinctions | Adequate | Link rewriting/availability treatment unverified |
| Relationships -> Review Findings | FR-01 findings plus KG-09 current dispositions; not every term has an individual adverse finding | Weak | Proposed companion is absent; no invented per-concept finding |
| Review Findings -> Reservations | FR-02 all ten reservations and scoped review context | Weak | Endpoints exist; selected LX entrance cannot reach FR |
| Reservations -> Current Status | AM-01 plus preserved historical FR-03; subsequent PR/PSR status in proposed companion | Weak | Dated overlay and forward/return routes untested |
| Any claim -> Evidence availability | Source provenance exists; public permission/destination unknown | Insufficient | Authorised destinations/notices not supplied |

KG-06 establishes address sets for all forty concepts, **not** forty
successful public reading journeys. The 33-document historical probe remains
Narrative 5/33, LX-01 10/33, IA-01 33/33. Those denominators cannot be compared
as success rates for the new eleven-document selection.

The current eleven-document selection probe instead finds LX-01 reaches
**7/11**, and no FR report. It counts existing Markdown inline and
reference-definition links, including self/anchor links, between selected
files; start counts as reachable. Outside targets are not traversed.
It is a structural probe, not proof of reader comprehension.
All 488 local target occurrences resolve in this repository: 443 internal
to the selection, 45 outside (16 distinct outside destinations). Resolution
does not imply permission, release-layout validity or review reachability.

## Illustrative exact endpoints, not claimed successful journeys

| Reader Task | Known Source Addresses | Missing Candidate Leg |
|---|---|---|
| Platform identity | [C01 Chorais][C1], [Graph][G], [BR][B], FR-01/02 | Context/return bridge and approved deeper-evidence notices |
| Stage/process Resolution | [C22 Resolution][C22], LX-03, BR-03; KGF-04 in [KG-09][K9] | Current limits reachable without manually finding a separate suite |
| Provider Memory clarity | [C30 Provider Memory][C30], FR-01 FND-03, FR-02 RSV-06; KGF-03/07 | Honest context-free gap notice, not an invented explanation |
| AM-01 status | [FR-03][F3] -> [AM-01][AM] -> [Level 4][L4] | Checked forward route from historical snapshots and return context |

The arrows in the last row describe the **required chain**, not existing
inline links from FR-03. Approval of source addresses is not assumed.

## What remains to verify

In the actual future collection, execute the
[DPC-04 exercises](DPC-04-minimum-navigation-controls-draft.md#concrete-minimum-reader-exercise),
check the all-term index/essential targets, inspect every distributed unit's
status and link treatment, and record unresolved limitations. Evidence
availability must be truthful even when the primary source cannot be included.

Only then can the question "without expert assistance" receive a positive
candidate-specific answer. This assessment verifies that the **sources to
build such a chain exist**, and identifies why that chain is not currently
demonstrated. New DPC report links do not repair older source entrances.

[K6]: ../chorais-knowledge-graph-validation-01/KG-06-traceability-validation-draft.md
[K5]: ../chorais-knowledge-graph-validation-01/KG-05-navigation-failure-report-draft.md
[K9]: ../chorais-knowledge-graph-validation-01/KG-09-findings-register-draft.md
[X1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md
[X3]: ../../../website/chorais/generated/foundations-lexicon/LX-03-relationship-index-draft.md
[C1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c01-chorais
[C22]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c22-resolution
[C30]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c30-provider-memory
[G]: ../../../docs/foundations/foundation-concept-graph-draft.md
[B]: ../../../docs/foundations/boundary-register-draft.md
[F1]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-01-findings-report.md
[F2]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-02-reservations-register.md
[F3]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-03-required-amendments.md
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
[L4]: ../../../docs/foundations/documentation-entry-framework-draft.md#level-4---boundaries
