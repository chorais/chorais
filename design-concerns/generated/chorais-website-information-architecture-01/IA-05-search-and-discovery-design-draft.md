# IA-05 Search and Discovery Design

**CHORAIS-WEBSITE-INFORMATION-ARCHITECTURE-01 | DRAFT - PENDING REVIEW**

## Proposed behaviour, not an existing search feature

Use the [routing matrix](IA-03-concept-routing-matrix-draft.md), [LX-01][LX1],
[LX-02][LX2], [LX-03][LX3] and [LX-05][LX5]. Search patterns below are anticipated
questions, not search-log observations or evidence of recurring confusion.
No search engine, analytics or redirect configuration is implemented.

## Retrieval and result contract

1. Index only the disclosure-approved publication corpus; never crawl private
   source records because they appear in provenance.
2. Prefer exact canonical names/C identifiers, then presentation variants,
   then qualified topic/disambiguation matches, then approved body text.
   The displayed canonical name must survive normalisation.
3. Offer filters for topic, corpus and source/publication status. Audience
   routes are optional lenses, not permissions or exclusions; U is not low rank.
4. Every result shows canonical term, scope, Draft badge, source snapshot and
   links to definition/context, distinctions and Evidence. A snippet cannot
   lose negation, a hypothetical label or an edge's scope qualification.
5. If several concepts match, ask the reader to choose. Never silently replace
   an unfamiliar term with a neighbouring concept.
6. If the approved index lacks an answer, say so and offer relevant existing
   references. Do not generate an invented installation procedure or capability
   claim. If a bundled index fails to load, show a distinct search-unavailable
   message and ordinary alphabetical/section links, not a false zero-result.

## Common search patterns and alias handling

An alias below is proposed lookup vocabulary, not a technical alias,
architectural equivalence or new doctrine.

| Query / pattern | First destination | Additional guidance and source |
|---|---|---|
| What is Chorais? | Foundations / What Is Chorais (C01) | Purpose before components; Narrative sections 1-3 |
| Host vs Engine | Contrast view with separate C14 and C16 entries | Include C15 translation; AC-13-17, not a parent/child authority diagram |
| Host Authority | C14 Host, responsibility facet | Show C09 context; do not make Host the owner of all platform authority |
| Replay; Which Replay? | C25 scope chooser | Separate C26 and C27; C28 is a Restart contrast, not a third replay variant |
| RegistryHub | Exact C17 entry/section | Offer C06 Registry context. **Do not redirect RegistryHub to Registry as a synonym**; AC-18/19 |
| Registry | Exact C06 entry | Optional C17 mechanism example; never substitute a mechanism definition |
| Federation | C08 with C32 authority-domain context | Require actual independent-domain crossing, not topology; AC-41-44 |
| Memory Boundary; Memory Boundaries | C31 entry | Singular/plural lookup normalisation from LX-05; not C15 or a storage backend |
| Provider Memory | Exact C30 entry | Show C29/C31 contrasts and TG-06; do not expand context-free speculatively |
| Providers; provider | C40 when the capability-role sense is intended | Offer explicit sense choice if memory content also matches; never alias C40 to C30 |
| Discovery vs Selection | Separate C19/C21 with C20 context | AC-20/24; visibility is not choice |
| Selection vs Resolution | Separate C21/C22 and stage/process qualifier | AC-21/25; do not imply a universal pipeline |
| Freeze vs Replay; Replay vs Restart | Separate C24/C25/C28 comparison choices | AC-26-33; identify the selected replay scope |
| Governance | C02 with three scope choices | Keep C11/C12/C13 separately named; no universal approval label |
| Records | Programme Records or recorded-exchange sense choice | C33 is not C34 or C27; retain the question's scope |
| Scena; EffectiveIR; Envelopes | Exact C36/C37/C38 bounded references | TG-01/02/03/19; no invented syntax, pipeline or schema |
| Install Chorais; restart recovery guarantee | Explicit coverage-limit response | Foundations is not an installation manual or proof of recovery; TG-20/RSV-04 |

Capitalisation, spaces and hyphen variants may normalise to the **same**
canonical entry. Preserve token boundaries so `Memory Boundary` does not
become generic `Boundary`, and a query containing `Provider Memory` does not
collapse to `Providers`. C identifiers are stable lookup keys; display
normalisation must not merge their identities.

## Anti-collapse redirects

Recommended policy: use redirects only for a renamed/moved URL or display
variant of the **same** concept. No historical URL mapping is asserted here.
For distinct concepts, use a comparison or disambiguation result, with both
definitions available. Do not issue an HTTP/client-side semantic redirect.

| LX-02 group | Discovery treatment |
|---|---|
| AC-01-05 | Platform/component questions retain purpose and separate role labels |
| AC-06-12 | Governance searches expose actions/structure/evolution and advice/authority distinctions |
| AC-13-17 | Host/Boundary/Engine comparisons preserve authority, translation and capability |
| AC-18-25 | Registry/RegistryHub and stage/process questions retain distinct targets |
| AC-26-33 | Replay scope chooser plus Freeze/Restart contrasts; no execution guarantee |
| AC-34-40 | Memory context/mediation contrasts; no automatic sharing or trust |
| AC-41-44 | Authority-crossing context, not a distributed-systems synonym |
| AC-45-49 | Programme method, records and working roles remain separate |
| AC-50-56 | Search snippets retain reading/architecture, evidence/approval and illustration/outcome distinctions |
| AC-57-63 | Exact technical lookups preserve gaps, provenance, permission, mediation and stable audience meaning |

This incorporates all 63 constraints by reference, not a replacement
anti-collapse catalogue. "Likely to be confused" means preventive design risk;
recurrence remains Unknown.

## Static implementation boundary and acceptance examples

A future build may bundle an approved local index and progressive client-side
search. Plain HTML alphabetical lookup, section navigation and the replay
chooser remain available offline without JavaScript. No server/API dependency,
remote query service or collection of reader queries is required by this IA.

Before release, test the query table against the actual index, especially:

- RegistryHub returns C17 first, with C06 as a labelled context link.
- Memory Boundary and Provider Memory return C31 and C30, not C15 or C40.
- Replay offers C26/C27 and contrasts C28 without claiming redelegation.
- Scoped edges and negated capability claims retain qualifiers in snippets.
- Out-of-corpus and index-load failure are distinguishable.
- Root hosting, project-prefix hosting and offline lookup reach the same
  canonical targets and visible Draft/Evidence notices.

These are specified tests, **not executed search acceptance results**.
Publication gating remains in
[IA-09](IA-09-publication-readiness-assessment-draft.md).

[LX1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md
[LX2]: ../../../website/chorais/generated/foundations-lexicon/LX-02-anti-collapse-index-draft.md
[LX3]: ../../../website/chorais/generated/foundations-lexicon/LX-03-relationship-index-draft.md
[LX5]: ../../../website/chorais/generated/foundations-lexicon/LX-05-terminology-gap-report-draft.md
