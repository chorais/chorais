# KG-03 Ambiguity Catalogue

**CHORAIS-KNOWLEDGE-GRAPH-VALIDATION-01 | DRAFT - PENDING REVIEW**

This catalogue distinguishes unresolved explanation from contradictions and
intentional scope limits. It does not repair terminology. All twelve Partial
question outcomes in [KG-02](KG-02-challenge-evaluation-matrix-draft.md) are
covered below, together with the principal misleading shortcuts exposed by
otherwise answerable questions. Finding records and severity reasons are in
[KG-09](KG-09-findings-register-draft.md).

| Issue | Questions | Reason / observed limit | Affected Concepts | Sources | Finding / Severity |
|---|---|---|---|---|---|
| Old status versus subsequent disposition | Q038, Q039, Q156, Q193, Q195 | FR-03/LX-05/DM retain Open; the later AM record and IA overlay resolve the chronology, but older entry points cannot discover them through current links | Federation, authority domains, Chorais | [FR-03][R3], [AM-01][AM], [IA-08][I8], [LX-05][X5] | KGF-02 / Moderate |
| Term lookup versus complete corpus route | Q037, Q039 | The source is not absent, but the original Narrative and Lexicon do not link forward to later suites; apparent completeness depends on entry point | All 40 concepts | [Narrative][N], [LX-01][X1], [IA-01][I1] | KGF-01 / Major |
| Context-free Provider Memory | Q124 | Scope explicitly retains the phrase without explaining which context is removed. Cross-execution sharing is clear; the stronger interpretation is not | Provider Memory | [C30][L30], [TG-06][X5], [FND-03][R1] | KGF-03 / Minor |
| Process-sense versus stage-sense Resolution | Q077, Q078, Q090 | Scope warnings resist a universal pipeline, but no paired worked example shows how a reader recognises the two senses in use | Resolution, Selection, Admission | [C22][L22], [Narrative 6][N6], [DM-03][D3] | KGF-04 / Moderate |
| Governs without its object/scope caption | Q044, Q052, Q056, Q057 | C09 denotes a design model and interaction context. The supplied caption/catalogue separates E14/E16/E15; a detached arrow does not | Engine Boundaries, Host, architectural/programme governance | [Graph projections][GV], [FND-02][R1], [IA-06][I6] | KGF-05 / Minor |
| Bounded role versus complete technical contract | Q064, Q066 | Class-schema separation and exchange-carriage roles exist; conversion mapping and a fully specified exchange do not | Chorais, Envelopes, Engine Boundaries | [Graph classes][G1], [C38][L38], [LX-05][X5] | KGF-06 / Observation |
| Ranked visibility versus choice | Q183 | Discovery/Selection responsibilities remain distinct, but ranked-result mechanics are not specified; the hypothetical cannot settle an implementation boundary | Discovery, Selection | [BR-02][B02], [C19][L19], [C21][L21] | KGF-06 / Observation |
| Named mediation versus exact transformation rules | Q133, Q138 | Attribution, identity carriage and contextual restoration are described; an exhaustive procedure/policy is not | Memory Boundary | [Narrative 7][N7], [C31][L31], [LX-05][X5] | KGF-07 / Observation |
| Clear federation condition versus borderline domain classification | Q159 | An independent authority crossing is required, but detailed domain granularity/membership is outside this account | Authority Domains, Federation | [C32][L32], [Narrative 8][N8], [TG-08][X5] | KGF-08 / Observation |

## What did not become an ambiguity finding

- Unknown implementation support is not evidence that the responsibility
  model contradicts itself.
- Two replay scopes are intentionally different, not competing definitions
  of one execution mechanism.
- Source status, derived Draft status and publication status are different
  metadata, not necessarily conflicting authority claims.
- A concept's lack of a dedicated BR entry or outgoing edge does not establish
  absence of its distinction or evidence.
- The applied AM-01 wording now expressly disclaims implementation enforcement.
  Its original ambiguity is not reported as still present in the amended file.

[R3]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-03-required-amendments.md
[AM]: ../../../docs/foundations/amendments/AUTHORITY-CHORAIS-FOUNDATIONS-AMENDMENT-01/AM-01-application-review.md
[I8]: ../chorais-website-information-architecture-01/IA-08-traceability-architecture-draft.md
[X5]: ../../../website/chorais/generated/foundations-lexicon/LX-05-terminology-gap-report-draft.md
[N]: ../../../docs/foundations/foundations-narrative-draft.md
[X1]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md
[I1]: ../chorais-website-information-architecture-01/IA-01-site-hierarchy-draft.md
[L30]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c30-provider-memory
[R1]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-01-findings-report.md
[L22]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c22-resolution
[N6]: ../../../docs/foundations/foundations-narrative-draft.md#6-registry-and-participation
[D3]: ../chorais-concept-dependency-matrix-01/DM-03-learning-dependencies-draft.md
[GV]: ../../../docs/foundations/foundation-concept-graph-draft.md#2-visual-hierarchy
[I6]: ../chorais-website-information-architecture-01/IA-06-cross-link-strategy-draft.md
[G1]: ../../../docs/foundations/foundation-concept-graph-draft.md#1-relationship-classes-and-direction
[L38]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c38-envelopes
[B02]: ../../../docs/foundations/boundary-register-draft.md#br-02-discovery--selection
[L19]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c19-discovery
[L21]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c21-selection
[N7]: ../../../docs/foundations/foundations-narrative-draft.md#7-memory-and-continuity
[L31]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c31-memory-boundary
[L32]: ../../../website/chorais/generated/foundations-lexicon/LX-01-foundations-lexicon-draft.md#c32-authority-domains
[N8]: ../../../docs/foundations/foundations-narrative-draft.md#8-federation-and-authority
