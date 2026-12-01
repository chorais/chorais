# DM-05 Concept Bottlenecks

**CHORAIS-CONCEPT-DEPENDENCY-MATRIX-01 | DRAFT - PENDING REVIEW**

## Demonstration, not assumed importance

The following analysis uses [LX-03][LX3] for semantic adjacency and the
proposed [DM-03 ordinary contexts](DM-03-learning-dependencies-draft.md) for
learning reach. It does not rerank authority, implementation criticality or
observed reader difficulty.

Semantic neighbours count distinct adjacent concepts regardless of edge
direction; Host's two connections to C09 count as one neighbour. Direct
learners count DM-03 rows naming the concept. Reach counts unique downstream
concepts in that proposed context model, excluding the starting node and all
scoped additions. The common opening is not inserted again into every row.

| Concept | Semantic neighbours | Direct learners | Learning reach |
|---|---:|---:|---:|
| C01 Chorais | 12 | 4 | 30 |
| C02 Governance | 4 | 9 | 24 |
| C04 Runtime | 4 | 5 | 14 |
| C39 Participants | 1 | 2 | 11 |
| C06 Registry | 4 | 6 | 9 |
| C09 Engine Boundaries | 7 | 5 | 5 |
| C07 Memory | 4 | 2 | 3 |
| C13 Programme Governance | 3 | 1 | 3 |
| C10 Fugue | 4 | 2 | 2 |
| C25 Replay | 2 | 2 | 2 |
| C32 Authority Domains | 1 | 1 | 1 |
| C14 Host | 1 | 0 | 0 |

Examples make the counts interpretable: C06 directly contextualises
C17/C18/C19/C20/C22/C23; C09 directly contextualises C14/C15/C16/C27/C38.
C39 reaches many later participation explanations despite only one semantic
neighbour. C01 has no outgoing semantic edge but remains the purpose-first
entry. No edge direction is changed to manufacture these results.

Thus Governance and Registry are demonstrable learning junctions in this
proposal, not merely assumed hubs. Authority is not a standalone graph node:
LX-01 C02/C14/C32 discuss its different contexts. No combined "Authority"
centrality score or hierarchy is fabricated. Low reach does not mean low
architectural importance; Host is the clearest counterexample.

## Type D: gap-driven bottlenecks

These implications reference [LX-05][LX5] rather than recreate its gap register.
They do not block the introductory roles already explained there.

| LX-05 gap | Potential bottleneck | Documentation implication before deeper teaching |
|---|---|---|
| TG-01/02/03/19 | Technical onboarding into C36/C37/C38 | Need source-backed construct/representation/exchange detail before teaching syntax, pipeline or payload mechanics |
| TG-04/05 | Detailed candidate/admission explanation | Need documented structures/criteria before examples imply complete mechanics |
| TG-06; FND-03 | C30 reader comprehension | Need a grounded clarification of retained terminology before relying on an expanded meaning of context-free |
| TG-07/08 | Provider taxonomy and authority-domain examples | Need evidenced role/domain boundaries before presenting a general taxonomy |
| TG-09/10 | Memory policy/ownership explanations | Need actual policy/ownership evidence before filling unspecified rules; do not copy the engine role model |
| TG-11/13/18 | Record precedence and implementation references | Need scoped source evidence, not a generic precedence rule or status promotion |
| TG-12/17/20 | Effectiveness/adoption/recovery claims | Need empirical or implementation evidence before such claims; roles can still be introduced |
| TG-14/15/16 | Audience-specific onboarding | Preserve absent dedicated boundaries, U cells and starred mappings rather than invent exact depth |
| TG-21; FND-01/AM-01 | Reuse of the Level 4 rationale | Author clarification remains required; no operational prevention claim is propagated |

These are conditional documentation dependencies, not new commissioned
implementations or mandatory new artefacts. Counts demonstrate structure
within this proposal; user testing could change the learning model without
changing the semantic catalogue.

[LX3]: ../../../website/chorais/generated/foundations-lexicon/LX-03-relationship-index-draft.md
[LX5]: ../../../website/chorais/generated/foundations-lexicon/LX-05-terminology-gap-report-draft.md
