# PR-05 Traceability Review

**AUTHORITY-CHORAIS-PUBLICATION-REVIEW-01 | DRAFT - PENDING REVIEW**  
**Review only. No authority decision.**

## Rating basis

Strong: explicit scoped sources and usable joins in the assessed context.
Adequate: endpoints and interpretable joins exist with stated manual effort.
Weak: an important supported-entry leg cannot be followed without an unlinked
jump. Insufficient: required evidence or an assessed output is not supplied.
These are publication-review ratings, not KG numeric scores.

| Trace Type | Existing repository package | Publication-output assurance | Evidence / reason |
|---|---|---|---|
| Concept Traceability | Adequate | Insufficient | [LX-01][X1], [LX-03][X3] and [KG-06][K6] provide all 40 address sets; strict term-start review chains remain Partial. The content model is strong, entry-to-review completion is not |
| Evidence Traceability | Adequate | Insufficient | [Narrative evidence][NE] and term/graph locators distinguish reported primary evidence, interviews and synthesis. No fresh primary-source audit or authorised public mapping establishes public verification |
| Review Traceability | Weak from original Foundations/LX entrances; Adequate via IA-01 | Insufficient | [KG-05][K5] demonstrates no forward review bridge from older entrances. [IA-08][I8] supplies a model and AM overlay, not implementation at every entry |
| Publication Traceability | Adequate as a proposed source/status model | Insufficient | IA-08 defines hashes, source-to-output mapping, review history and disclosure limits; [IA-09][I9]/[KG-08][K8] identify missing candidate/export evidence |

**End-to-end result: Weak from the older supported concept entrances.**
A reviewer who separately locates IA-01 can reconstruct the whole scoped
chain. That is not equivalent to a public reader following every entry route.
The uniform KG T4 endpoint scores do not contradict this result: they assess
reported evidence endpoints, not strict clickable review-chain completeness.

## Chain assessment

| Leg | Current support | Remaining boundary |
|---|---|---|
| Concept -> definition | C identifiers and all 40 LX-01 entries | Bounded draft summaries, not ratified definitions or full specifications |
| Definition -> relationships | LX-01 E keys and LX-03 with original direction/type/scope | Navigation inverse does not create inverse semantic edges |
| Relationships -> distinctions | LX-02 and BR crosswalk, plus qualified source scopes | Not every term has a dedicated BR entry; do not fabricate one |
| Concept -> foundation evidence | Narrative/Graph/framework and reported F/R locators | C36/C37/C38 have explicit Graph/framework routes, not standalone Narrative definitions |
| Evidence -> review coverage/finding | FR-01 covers five source drafts, including Graph inventory | Requires unlinked manual jump from LX; coverage is not per-concept approval. No specific finding is a valid explicit state |
| Review -> current disposition/reservations | AM-01 resolves wording; FR-02 retains ten reservations; KG and PR add subsequent assessments | Historical Open remains snapshot truth; later record must be discoverable rather than overwritten |
| Source -> published projection | IA-08 prescribes exact source/hash/status and disclosure mapping | No actual projected output supplied; cannot attest to public chain or backlinks |

## Reproduced evidence and limits

Recomputed directed reachability on the unchanged **33 pre-KG Markdown
sources** confirms Narrative 5/33, LX-01 10/33, IA-01 33/33. Edges are
existing inline/reference-definition links to those documents; the starting
document counts. Directory links, plain IDs, metadata contents, editor
browsing, proposed website routes and later KG/PR links are excluded.
This reproduces KGF-01's bounded defect; it is not a crawl of a live site.

All 43 review input snapshots are recorded separately. Later reports link
backwards into the corpus but do not add a forward edge to an unchanged
older page. This review's source map therefore does not close KGF-01.

## Recommendation

Use the existing IA-02/06/08 presentation contract to create a commissioned
current entry/status bridge and preserve source return links. In the actual
candidate, test all 40 concept entries, eight audience entrances, reference
lookups, Evidence paths and any search/comparison result to definition,
relationships, distinctions, source/status, applicable review and FR-02.
Record explicit evidence limits where public source content is unavailable.

This recommendation follows KGF-01/02/10 and RSV-01/02/10, reduces detached
claims and stale-status interpretation, and does not require disclosing
private sources or re-auditing all upstream evidence. Acceptance conditions
are [M-01 through M-04](PR-08-publication-conditions-draft.md#mandatory-conditions).

[X1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md
[X3]: ../../../website/chorais/generated/foundations-lexicon/LX-03-relationship-index-draft.md
[NE]: ../../../docs/foundations/foundations-narrative-draft.md#evidence-and-traceability
[K5]: ../chorais-knowledge-graph-validation-01/KG-05-navigation-failure-report-draft.md
[K6]: ../chorais-knowledge-graph-validation-01/KG-06-traceability-validation-draft.md
[K8]: ../chorais-knowledge-graph-validation-01/KG-08-publication-readiness-validation-draft.md
[I8]: ../chorais-website-information-architecture-01/IA-08-traceability-architecture-draft.md
[I9]: ../chorais-website-information-architecture-01/IA-09-publication-readiness-assessment-draft.md
