# IA-08 Traceability Architecture

**CHORAIS-WEBSITE-INFORMATION-ARCHITECTURE-01 | DRAFT - PENDING REVIEW**

## Traceability invariant

Every projected concept explanation, audience stop, reference lookup and search
result must retain this navigable chain:

```text
Concept C identifier
  -> LX-01 definition, scope and status
  -> LX-03 existing relationships with direction, E key and scope
  -> LX-02 distinctions and applicable Boundary Register entry
  -> LX-01 evidence locators / Narrative or Graph / reported source register
  -> FR-01 review coverage and any applicable finding
  -> FR-02 reservations, amendment history and current publication status
```

These are documentation links, not semantic graph edges, authority transfers
or an execution pipeline. A missing dedicated Narrative/BR passage is stated
explicitly; it is not repaired by an invented citation.

## Concept traceability model

| Field | Resolution rule | Existing evidence |
|---|---|---|
| Term | Canonical C identifier and label; one projected definition source | All 40 [IA-03](IA-03-concept-routing-matrix-draft.md) rows link to [LX-01][LX1] |
| Lexicon Entry | Preserve summary, scope, anti-collapse, evidence and Draft status | LX-01; no audience-specific replacement definition |
| Relationship Index | Existing incident E records, with original direction/type/scope | [LX-03][LX3]; reciprocal browsing does not invent an inverse edge |
| Boundary Register | Applicable BR locator through LX-01 evidence and [LX-02][LX2] crosswalk | [Boundary Register][BR]; no dedicated entry is a permitted explicit state |
| Review Findings | Applicable finding if identified; otherwise "No specific finding identified in this scoped review" | [FR-01][FR1] coverage is not per-concept ratification |
| Learning Context | Existing DM-03 recommendation, labelled separately | [DM-03][DM3], not a new semantic dependency |
| Gaps and Reservations | Relevant TG items plus discoverable full FR-02 | [LX-05][LX5], [FR-02][FR2]; U and Recurrence Unknown retained |
| Current Disposition | Historical finding plus subsequent scoped amendment, without deleting either | [AM-01][AM] and [IA-09](IA-09-publication-readiness-assessment-draft.md) |

### Worked concept traces

| Term | Lexicon Entry | Relationship Index | Boundary Register | Review Findings |
|---|---|---|---|---|
| Federation | [C08][C08] | LX-03 E07/E39, actual crossing condition | BR-11, via LX-02 AC-41-44 context | FND-01 affects Level 4 explanation; AM-01 satisfies that correction, not implementation proof |
| Engine Boundaries | [C09][C09] | E08/E14/E16-E21, retaining design and invocation senses | BR-05/06 and role distinctions; not an invented BR for every role | FND-02 remains a non-blocking scope-presentation recommendation |
| Provider Memory | [C30][C30] | E35/E38, context and mediation scope | BR-09; BR-10 for mediation context | FND-03/TG-06 explanation limit remains; no new meaning of context-free |
| Scena | [C36][C36] | E44 | No dedicated term-specific BR entry; TG-14/19 retained | No specific finding identified; Graph/Framework coverage is not a standalone Narrative definition |

The same model applies to all IA-03 rows. Supporting edges may be incoming-only.
There is no requirement to invent outgoing edges for C01/C27/C32.

## Evidence traceability model

| Narrative | Source Reference | Review Coverage | Publication Status |
|---|---|---|---|
| Sections 1-3 | Reported R001/R002 | FR-01 five-file scope and audience/platform checks | Draft; illustrative premise, not measured improvement |
| Section 4 | Reported R008 | Governance-scope review | Draft; recommendation/authority separation preserved |
| Section 5 | Reported R003 refined by R004; F02/F06 | Responsibility review and FND-02 presentation context | Draft; original source labels do not certify conformance |
| Section 6 | Reported R005 refined by R006; F07-F10/F17 | Registry/replay review | Draft; scoped stages, failure and replay limits retained |
| Sections 7-8 | Reported R007/F11; R003/R004/F12 | Memory/federation review, FND-01/FND-03 context | Draft; AM-01 corrects wording only |
| Section 9 | Reported R001/R008; F14/F15/F18 | Programme/history review | Draft; chronology remains interview-sourced |
| Conclusion and uncertainties | Reported R009/R010 and U-01 through U-08 | Audience, evidence and uncertainty review | Draft; intended outcomes are not observations |

Reported identifiers resolve through the [Narrative evidence table][NE] and
its linked source register. This commission does not re-audit primary records.
For C36/C37/C38 use the explicit Graph/LX-01 evidence route; do not claim a
standalone Narrative definition where LX-05 records none.

### Disclosure-aware export

Maintain a publication mapping from approved source identity/locator/status
to its approved public or bundled destination. Public availability is Unknown
until assessed; existing local links are not disclosure permission.

If a record is not available in the approved export, display an authorised
provenance notice or summary preserving its scope/status, with an explicit
availability state. Do not copy restricted text or automatically expose an
internal path. If even the metadata/summary lacks approval, hold the affected
public content rather than fabricate an evidence trail. Preserve full local
provenance privately only within the authorised repository workflow.

An offline build uses the same approval boundary. Traceability can honestly
end at a disclosed evidence limit; it must not pretend the record was publicly
reviewed or silently discard provenance.

## Review traceability model

| Finding | Affected Artefacts | Status | Closure Evidence |
|---|---|---|---|
| FND-01 / AM-01 | Entry Framework Level 4 rationale; propagated pre-amendment references in LX-05/DM | Required wording correction satisfied after application; original Moderate finding preserved historically | [AM-01 applied text and four acceptance checks][AM] |
| FND-02 | Graph governance projection/captions, especially E14/E15/E16 | Minor; non-blocking recommendation retained | No closure asserted; preserve scope in every extracted presentation |
| FND-03 | Provider Memory first-reader explanation | Minor; non-blocking recommendation retained | No closure asserted; TG-06 remains explicit |
| RSV-01 through RSV-10 | Publication evidence and scoped uncertainties | Reservations retained, not new defects or closed by AM-01 | FR-02 plus future claim/target-specific evidence, not supplied by this IA |

The original review counts were Critical 0, Major 0, Moderate 1 and Minor 2.
Do not rewrite historical counts to imply the Moderate finding never existed.
Do not classify every concept as having a finding merely because it was in scope.

## Publication traceability model

| Published Content | Draft Source | Review History | Reservations |
|---|---|---|---|
| A future topic explanation | Exact source path/locator, input hash, C identifiers and selected LX/DM snapshot | Original FR scope plus applicable finding and AM-01 overlay | Relevant U/TG items and FR-02 link |
| A future lexicon/index projection | LX-01 through LX-05 identity and hash; original labels preserved | Extraction validation distinguished from Foundations review | TG limits, original source-review scope and stale-status annotation |
| A future audience route/search result | IA route/query design plus LX-04/DM-04 sources and concept links | IA self-check is not independent approval | Untested comprehension/search/rendering and disclosure limits |
| A future status/evidence page | FR-01 through FR-05 historical snapshots plus AM-01 and current IA-09 | Show original assessment and subsequent events separately | No silent replacement of Not Ready with Publication Ready |

Required build metadata: page/anchor identity; source identities and locators;
source hashes; generator identity/revision; original graph revision; generation
date; content status; publication state; related finding/amendment/reservation
keys; approved evidence mapping; source-to-output backlink map. These are
proposed publication metadata, not additions to the Chorais runtime model.

The [IA generation manifest](generation-manifest.json) captures the 23 specified
source artefacts plus AM-01. It records the intentional Entry Framework hash
change. Old review/LX/DM manifests remain historical; their earlier validation
does not attest to unchanged current sources after AM-01.

## Route-level traceability checks for implementation

Test entry through Home, each of eight learning paths, each of 40 deep links,
direct reference anchors, search, comparisons and Evidence backlinks.
For each, definition, distinctions, source/status, applicable review history
and reservations must be reachable through the shared panel. Browser Back
and explicit return links must not require an online session.

These controls specify how traceability survives every route. This commission
checks the Markdown source mappings, not a rendered site's reachability.
No website or publication test is claimed.

[LX1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md
[LX2]: ../../../website/chorais/generated/foundations-lexicon/LX-02-anti-collapse-index-draft.md
[LX3]: ../../../website/chorais/generated/foundations-lexicon/LX-03-relationship-index-draft.md
[LX5]: ../../../website/chorais/generated/foundations-lexicon/LX-05-terminology-gap-report-draft.md
[BR]: ../../../docs/foundations/boundary-register-draft.md
[FR1]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-01-findings-report.md
[FR2]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-02-reservations-register.md
[DM3]: ../chorais-concept-dependency-matrix-01/DM-03-learning-dependencies-draft.md
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
[C08]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c08-federation
[C09]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c09-engine-boundaries
[C30]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c30-provider-memory
[C36]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c36-scena
[NE]: ../../../docs/foundations/foundations-narrative-draft.md#evidence-and-traceability
